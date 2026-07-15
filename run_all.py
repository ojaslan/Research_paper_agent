import subprocess
import time
import os
import signal

BASE_DIR = r"E:\research_project"

services = [
    ("Auth Service", os.path.join(BASE_DIR, "auth_service"), 8000),
    ("Literature Review", os.path.join(BASE_DIR, "literature_review"), 8001),
    ("Summarizer", os.path.join(BASE_DIR, "rp_summarizer"), 8002),
    ("Gap Finder", os.path.join(BASE_DIR, "gap_finder"), 8003),
    ("Paper Generator", os.path.join(BASE_DIR, "paper_generator"), 8004),
    ("API Gateway", os.path.join(BASE_DIR, "api_gateway"), 8005),
]

processes = []


def kill_port(port):
    try:
        result = subprocess.check_output(
            f'netstat -ano | findstr :{port}',
            shell=True,
            text=True
        )

        for line in result.splitlines():
            if "LISTENING" in line:
                pid = line.strip().split()[-1]
                print(f"🛑 Killing port {port} PID {pid}")
                subprocess.run(f"taskkill /PID {pid} /F", shell=True)

    except subprocess.CalledProcessError:
        pass


def start_django_service(name, path, port):
    print(f"\n🚀 Starting {name} on port {port}")

    return subprocess.Popen(
        ["python", "manage.py", "runserver", f"127.0.0.1:{port}"],
        cwd=path,
        creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
    )


def start_frontend():
    frontend_path = os.path.join(BASE_DIR, "frontend")

    print("\n🚀 Starting Frontend on port 8080")

    return subprocess.Popen(
        ["python", "-m", "http.server", "8080"],
        cwd=frontend_path,
        creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
    )


if __name__ == "__main__":
    try:
        print("🧹 Cleaning old ports...")

        for _, _, port in services:
            kill_port(port)

        kill_port(8080)
        time.sleep(2)

        for name, path, port in services:
            p = start_django_service(name, path, port)
            processes.append(p)
            time.sleep(3)

        frontend = start_frontend()
        processes.append(frontend)

        print("\n✅ ALL SERVICES RUNNING")
        print("👉 Frontend: http://127.0.0.1:8080")
        print("👉 Auth API: http://127.0.0.1:8000/api/auth/register/")

        for p in processes:
            p.wait()

    except KeyboardInterrupt:
        print("\n❌ Shutting down...")
        for p in processes:
            try:
                p.send_signal(signal.CTRL_BREAK_EVENT)
            except Exception:
                p.terminate()