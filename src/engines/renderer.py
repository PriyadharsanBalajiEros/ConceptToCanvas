from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from src.core.config import PipelineConfig


class RenderEngine:
    def __init__(self, config: PipelineConfig):
        self.config = config
        self.config.ensure_dirs()
        self.tts = self._init_tts()

    def _init_tts(self):
        try:
            import torch
            from TTS.api import TTS

            device = "cuda" if torch.cuda.is_available() else "cpu"
            print(f"Initializing TTS on {device} ...")
            # Using xtts_v2 as it's good for long text
            return TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)
        except Exception as exc:
            print(f"TTS unavailable, rendering video without narration audio: {exc}")
            return None

    def _extract_narration(self, script_path: Path) -> str:
        for line in script_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("# NARRATION:"):
                return line.split(":", 1)[1].strip()
        return "Educational content overview."

    def generate_narration(self, text: str, output_path: Path) -> bool:
        if self.tts is None:
            return False
        # Limit text length per chunk if needed, but xtts deals well with sentences
        self.tts.tts_to_file(text=text, file_path=str(output_path), language="en")
        return True

    def _find_rendered_video(self, output_name: str) -> Path | None:
        # Manim puts outputs in a nested structure by default
        # videos_dir/videos/MainScene/1080p60/output_name
        matches = sorted(self.config.videos_dir.rglob(output_name))
        return matches[-1] if matches else None

    def render_manim(self, script_path: Path, output_name: str) -> Path:
        command = [
            sys.executable,
            "-m",
            "manim",
            f"-q{self.config.render_quality}",
            str(script_path),
            "MainScene",
            "--media_dir",
            str(self.config.videos_dir),
            "--output_file",
            output_name,
        ]
        print(f"Rendering {script_path.name} with command: {' '.join(command)}")
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode != 0:
            error_text = (result.stderr or result.stdout or "").strip()
            print(f"Manim Error for {script_path.name}:\n{error_text}")
            raise RuntimeError(f"Manim render failed for {script_path.name}:\n{error_text}")

        rendered = self._find_rendered_video(output_name)
        if rendered is None:
            raise FileNotFoundError(f"Rendered video {output_name} was not found under {self.config.videos_dir}")
        return rendered

    def combine_audio_video(self, video_path: Path, audio_path: Path, final_path: Path) -> None:
        # -shortest ensures video ends when audio ends (or vice versa, but usually we want to see the whole animation)
        # Actually for educational vids, if audio is longer, we might want to freeze the last frame.
        # But for now, let's just combine them.
        command = [
            "ffmpeg",
            "-y",
            "-i", str(video_path),
            "-i", str(audio_path),
            "-filter_complex", "[0:v]settb=AVTB,setpts=PTS-STARTPTS[v];[1:a]asetpb=AVTB,asetpts=PTS-STARTPTS[a]",
            "-map", "[v]",
            "-map", "[a]",
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-strict", "experimental",
            str(final_path),
        ]
        # Simpler command if we don't care about precise sync issues
        command_simple = [
            "ffmpeg", "-y",
            "-i", str(video_path),
            "-i", str(audio_path),
            "-c:v", "copy",
            "-c:a", "aac",
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-shortest",
            str(final_path)
        ]
        
        print(f"Combining audio and video into {final_path.name}")
        subprocess.run(command_simple, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def process_script(self, script_path: Path) -> None:
        base_name = script_path.stem
        audio_path = self.config.audio_dir / f"{base_name}.wav"
        final_path = self.config.videos_dir / f"{base_name}_final.mp4"
        output_name = f"{base_name}_raw.mp4"

        narration = self._extract_narration(script_path)
        has_audio = False
        if self.tts is not None:
            try:
                print(f"Generating narration for {base_name} ...")
                has_audio = self.generate_narration(narration, audio_path)
            except Exception as exc:
                print(f"Narration generation failed for {base_name}: {exc}")

        rendered_path = self.render_manim(script_path, output_name)
        if has_audio and audio_path.exists():
            self.combine_audio_video(rendered_path, audio_path, final_path)
            print(f"Successfully created final video: {final_path.name}")
        else:
            shutil.copy2(rendered_path, final_path)
            print(f"Rendered video without audio: {final_path.name}")

        if rendered_path.exists():
            rendered_path.unlink()

    def process_scripts(self) -> None:
        scripts = sorted(self.config.scripts_dir.glob("*_full.py"))
        print(f"Found {len(scripts)} combined script(s) in {self.config.scripts_dir}")
        for script_path in scripts:
            try:
                self.process_script(script_path)
            except Exception as exc:
                print(f"Process failed for {script_path.name}: {exc}")

        # Final cleanup of Manim directories to ensure only consolidated videos remain
        for folder in ["videos", "images", "Tex", "texts"]:
            folder_path = self.config.videos_dir / folder
            if folder_path.exists() and folder_path.is_dir():
                print(f"Cleaning up intermediate folder: {folder}")
                shutil.rmtree(folder_path, ignore_errors=True)
