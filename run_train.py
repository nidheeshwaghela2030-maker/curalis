import subprocess
import sys
import os
from pathlib import Path

def run_training():
    root_dir = Path(__file__).parent
    backend_path = root_dir / "backend"
    ml_path = root_dir / "backend" / "ml"
    
    # Set PYTHONPATH
    env = os.environ.copy()
    env["PYTHONPATH"] = f"{backend_path}{os.pathsep}{ml_path}"
    
    cmd = [
        sys.executable,
        "-c",
        "from ml_engine import train_and_save; print('Starting training...'); bundle = train_and_save(force=True); print('Training complete!')"
    ]
    
    print(f"Executing: {' '.join(cmd)}")
    print(f"With PYTHONPATH: {env['PYTHONPATH']}")
    
    process = subprocess.Popen(
        cmd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        universal_newlines=True
    )
    
    for line in process.stdout:
        print(line, end="")
        sys.stdout.flush()
        
    process.wait()
    if process.returncode == 0:
        print("\n✅ Training script finished successfully")
    else:
        print(f"\n❌ Training script failed with return code {process.returncode}")

if __name__ == "__main__":
    run_training()
