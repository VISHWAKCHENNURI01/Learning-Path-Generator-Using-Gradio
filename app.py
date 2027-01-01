
from learning_path_generator.ui import build_demo

demo = build_demo()

if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=None,
        show_error=True,
        theme="soft"
    )
