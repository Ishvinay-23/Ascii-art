from pathlib import Path
import gradio as gr

from load_data import load_and_validate_csv
from visualization import plot_histogram, plot_pie_chart, plot_bar_chart

# Output folder
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR.parent / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

def analyze_feedback(file_obj):
    """
    Main function triggered by Gradio button.
    """

    df, error = load_and_validate_csv(file_obj)
    if error:
        return None, None, None, error

    hist = plot_histogram(df, OUTPUT_DIR)
    pie = plot_pie_chart(df, OUTPUT_DIR)
    bar = plot_bar_chart(df, OUTPUT_DIR)

    summary = (
        f"Total students: {len(df)}\n"
        f"Average overall rating: {df['Overall'].mean():.2f}"
    )

    return hist, pie, bar, summary


# -------- Gradio UI --------
with gr.Blocks() as app:
    gr.Markdown("# Student Feedback Survey Analysis")

    gr.Markdown("#### Step 1: Upload the CSV file")
    file_input = gr.File(file_types=[".csv"])

    gr.Markdown("#### Step 2: Run Analysis")
    analyze_btn = gr.Button("Run Analysis")

    gr.Markdown("#### Step 3: View Results")

    hist_img = gr.Image(label="Histogram")
    pie_img = gr.Image(label="Pie Chart")
    bar_img = gr.Image(label="Bar Chart")

    summary_box = gr.Textbox(label="Summary", lines=4, interactive=False)

    analyze_btn.click(
        analyze_feedback,
        file_input,
        [hist_img, pie_img, bar_img, summary_box]
    )

app.launch(allowed_paths=[str(OUTPUT_DIR)])


#app.launch(share=True, allowed_paths=[str(OUTPUT_DIR)])


