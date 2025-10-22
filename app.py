import gradio as gr

def transform_text(text, transformation):
    """Apply the selected transformation to the input text"""
    if not text:
        return "Please enter some text to transform."
    
    if transformation == "Lowercase":
        return text.lower()
    elif transformation == "Uppercase":
        return text.upper()
    elif transformation == "Title Case":
        return text.title()
    elif transformation == "Capitalize":
        return text.capitalize()
    elif transformation == "Reverse":
        return text[::-1]
    elif transformation == "Remove Spaces":
        return text.replace(" ", "")
    elif transformation == "Count Words":
        word_count = len(text.split())
        char_count = len(text)
        return f"Words: {word_count}, Characters: {char_count}"
    elif transformation == "Swap Case":
        return text.swapcase()
    else:
        return text

# Create the Gradio interface
with gr.Blocks(title="Text Transformer") as app:
    gr.Markdown("# 🔤 Text Transformer")
    gr.Markdown("Enter text and choose a transformation to apply!")
    
    with gr.Row():
        with gr.Column():
            text_input = gr.Textbox(
                label="Input Text",
                placeholder="Enter your text here...",
                lines=4
            )
            
            transformation_dropdown = gr.Dropdown(
                choices=[
                    "Lowercase",
                    "Uppercase", 
                    "Title Case",
                    "Capitalize",
                    "Reverse",
                    "Remove Spaces",
                    "Count Words",
                    "Swap Case"
                ],
                value="Lowercase",
                label="Choose Transformation"
            )
            
            transform_button = gr.Button("Transform Text", variant="primary")
        
        with gr.Column():
            output_text = gr.Textbox(
                label="Transformed Text",
                lines=4,
                interactive=False
            )
    
    # Set up the event handler
    transform_button.click(
        fn=transform_text,
        inputs=[text_input, transformation_dropdown],
        outputs=output_text
    )
    
    # Also trigger on dropdown change for instant preview
    transformation_dropdown.change(
        fn=transform_text,
        inputs=[text_input, transformation_dropdown],
        outputs=output_text
    )
    
    # Examples section
    gr.Markdown("## Examples")
    gr.Examples(
        examples=[
            ["Hello World! This is a Test.", "Lowercase"],
            ["hello world! this is a test.", "Uppercase"],
            ["hello world! this is a test.", "Title Case"],
            ["The Quick Brown Fox", "Reverse"],
            ["Count the words in this sentence", "Count Words"]
        ],
        inputs=[text_input, transformation_dropdown],
        outputs=output_text,
        fn=transform_text
    )

# Launch the app
if __name__ == "__main__":
    app.launch(
        share=True,  # Creates a public link
        server_name="0.0.0.0",  # Makes it accessible from other devices on network
        server_port=8888
    )