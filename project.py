import os 
import pandas as pd 
import matplotlib.pyplot as plt
import gradio as gr

def analyze_feedback_from_df(df):
    required_columns = ['Teaching', 'Content', 'Interaction', 'Overall']
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        summary = f"missing columns: {missing_columns}\nAvailable :{list(df.columns)}"
        return summary, None, None, None
    
    summary = "preview of data:\n"
    summary+= str(df.head())+"\n\nsummary stats\n"
    summary+= str(df.describe())+"\n"

    #generate plots
    #histogram of feedback scores

    plt.figure()
    plt.hist(df['Overall'])
    plt.title("Overall Satisfaction Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Number of Students")
    hist_path = "hist.png"
    plt.savefig(hist_path)
    plt.close()

    #bar chart 
    mean_scores = df[['Teaching', 'Content', 'Interaction']].mean()
    plt.figure()
    mean_scores.plot(kind="bar")
    plt.title("Average Rating by Category")
    plt.ylabel("Average Rating")
    bar_path = "bar.png"
    plt.savefig(bar_path)
    plt.close()

    #pie chart
    plt.figure()
    mean_scores.plot(kind="pie", autopct='%1.1f%%')
    plt.title("Category-wise Satisfaction Share")
    plt.ylabel("")
    pie_path = "pie.png"
    plt.savefig(pie_path)
    plt.close()

    return summary, hist_path, bar_path, pie_path

print("current folder :", os.getcwd())
print("files :", os.listdir())
 
candidates = [f for f in os.listdir() if f.startswith("student_feedback") and f.endswith(".csv")]
if candidates:
    csv_path = os.path.join(os.getcwd(), candidates[0])
    print(f"loading data from {csv_path}")

else:
     csv_path = "F:\\student feedback survey analysis\\student_feedback.csv"

df = pd.read_csv(csv_path)
print("data loaded")
print(df.head())

def analyze_feedback(file):
    if not file:
        return "No file uploaded.", None, None, None
    df_uploaded = pd.read_csv(file.name)
    return analyze_feedback_from_df(df_uploaded)

#gradio interface
with gr.Blocks(title="Student Feedback Survey Analysis") as app:

    gr.Markdown("## 📊 Student Feedback Survey Analysis\nUpload your CSV to see trends & charts.")

    file_input = gr.File(label="Upload student_feedback.csv")
    summary_out = gr.Textbox(label="Dataset Summary", lines=12)
    img1 = gr.Image(label="Overall Satisfaction Histogram")
    img2 = gr.Image(label="Category-wise Bar Chart")
    img3 = gr.Image(label="Satisfaction Share Pie Chart")

    analyze_btn = gr.Button("Analyze Feedback")

    analyze_btn.click(
        fn=analyze_feedback,
        inputs=file_input,
        outputs=[summary_out, img1, img2, img3]
    )

app.launch(share=True)


   