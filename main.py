from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import subprocess
import tempfile
import os
import sys

app = FastAPI(title="Multi-Language AI Code API")

class CodeRequest(BaseModel):
    language: str
    code: str
    input_data: str = ""

@app.get("/")
def home():
    return {"message": "Multi-Language AI Code API is running!"}


@app.post("/run")
def run_code(request: CodeRequest):
    lang = request.language.lower()
    code = request.code
    input_data = request.input_data

    try:
        if lang in ["html", "css"]:
            return {"output": code}

        with tempfile.TemporaryDirectory() as tmpdir:

            # ================= PYTHON =================
            if lang == "python":
                file_path = os.path.join(tmpdir, "program.py")
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(code)

                result = subprocess.run(
                    [sys.executable, file_path],
                    input=input_data.encode(),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    timeout=5
                )

            # ================= JAVASCRIPT =================
            elif lang == "javascript":
                file_path = os.path.join(tmpdir, "program.js")
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(code)

                result = subprocess.run(
                    ["node", file_path],
                    input=input_data.encode(),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    timeout=5
                )

            # ================= PHP =================
            elif lang == "php":
                file_path = os.path.join(tmpdir, "program.php")
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(code)

                result = subprocess.run(
                    ["php", file_path],
                    input=input_data.encode(),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    timeout=5
                )

            # ================= C, C++, JAVA, C#, KOTLIN, RUST =================
            elif lang in ["c", "c++", "java", "c#", "kotlin", "rust"]:

                ext_map = {
                    "c": ("program.c", ["C:\\MinGW\\bin\\gcc.exe", "program.c", "-o", "program.exe"]),
                    "c++": ("program.cpp", ["C:\\MinGW\\bin\\g++.exe", "program.cpp", "-o", "program.exe"]),
                    "java": ("Program.java", ["javac", "Program.java"]),
                    "c#": ("Program.cs", ["C:\\Windows\\Microsoft.NET\\Framework\\v4.0.30319\\csc.exe", "Program.cs"]),
                    "kotlin": (
                        "Program.kt",
                        [
                            r"C:\Program Files\kotlinc\bin\kotlinc.bat",
                            "Program.kt",
                            "-include-runtime",
                            "-d",
                            "Program.jar"
                        ]
                    ),
                    "rust": ("program.rs", ["rustc", "program.rs", "-o", "program.exe"]),
                }

                file_name, compile_cmd = ext_map[lang]
                file_path = os.path.join(tmpdir, file_name)

                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(code)

                # Compile
                compile_process = subprocess.run(
                    compile_cmd,
                    cwd=tmpdir,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    timeout=15
                )

                # If compile error → return immediately
                if compile_process.returncode != 0:
                    return {
                        "output": compile_process.stderr.decode()
                    }

                # Execution command
                if lang == "java":
                    exec_cmd = ["java", "-cp", tmpdir, "Program"]
                elif lang == "kotlin":
                    exec_cmd = ["java", "-jar", os.path.join(tmpdir, "Program.jar")]
                elif lang == "c#":
                    exec_cmd = [os.path.join(tmpdir, "Program.exe")]
                else:
                    exec_cmd = [os.path.join(tmpdir, "program.exe")]

                result = subprocess.run(
                    exec_cmd,
                    cwd=tmpdir,
                    input=input_data.encode(),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    timeout=10
                )

            # ================= GO =================
            elif lang == "go":
                file_path = os.path.join(tmpdir, "program.go")
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(code)

                result = subprocess.run(
                    ["go", "run", "program.go"],
                    cwd=tmpdir,
                    input=input_data.encode(),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    timeout=10
                )

            # ================= R =================
            elif lang == "r":
                file_path = os.path.join(tmpdir, "program.R")
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(code)

                result = subprocess.run(
                    ["Rscript", "program.R"],
                    cwd=tmpdir,
                    input=input_data.encode(),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    timeout=10
                )

            else:
                raise HTTPException(status_code=400, detail="Language not supported")

        output = result.stdout.decode() + result.stderr.decode()
        return {"output": output}

    except subprocess.TimeoutExpired:
        return {"output": "Execution timed out (10 seconds limit)"}
    except Exception as e:
        return {"output": f"Error: {str(e)}"}