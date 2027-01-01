"""Gradio user interface."""
import json
import gradio as gr
from .service import LearningPathService

service = LearningPathService()

def generate_for_ui(skill):
    try:
        response = service.generate(skill)
        result = response["result"]
        stages = "\n".join(f"{i}. {x}" for i, x in enumerate(result["learning_stages"], 1))
        topics = "\n".join(f"{i}. {x}" for i, x in enumerate(result["key_topics"], 1))
        return (
            stages,
            topics,
            result["learning_goal_summary"],
            json.dumps(result, indent=2, ensure_ascii=False),
            f"Cache: {response['cache_status']} | Execution: {response['execution_seconds']} sec",
        )
    except Exception as exc:
        message = f"Error: {exc}"
        return message, message, message, message, "Request failed"

def build_demo():
    with gr.Blocks(title="AI Learning Path Generator") as demo:
        gr.Markdown(
            "# AI Learning Path Generator\n"
            "Enter a skill or domain to generate a structured learning roadmap."
        )
        skill = gr.Textbox(
            label="Target skill or domain",
            placeholder="Data Science, Pandas, RAG Evaluation",
            max_lines=1,
        )
        button = gr.Button("Generate Learning Path", variant="primary")
        with gr.Row():
            stages = gr.Textbox(label="Learning Stages", lines=6)
            topics = gr.Textbox(label="Key Topics", lines=10)
        summary = gr.Textbox(label="Learning Goal Summary", lines=3)
        output_json = gr.Code(label="JSON Output", language="json")
        status = gr.Textbox(label="Execution Details", interactive=False)
        outputs = [stages, topics, summary, output_json, status]
        button.click(generate_for_ui, inputs=skill, outputs=outputs)
        skill.submit(generate_for_ui, inputs=skill, outputs=outputs)
    return demo
