import gradio as gr
import urllib.request
import urllib.parse
import json

# 🌍 Language Dictionary
languages = {
    "Auto Detect": "auto",

    "English": "en", "Tamil": "ta", "Telugu": "te", "Kannada": "kn",
    "Malayalam": "ml", "Hindi": "hi", "Bengali": "bn", "Gujarati": "gu",
    "Marathi": "mr", "Punjabi": "pa", "Urdu": "ur",

    "Spanish": "es", "French": "fr", "German": "de", "Italian": "it",
    "Portuguese": "pt", "Dutch": "nl", "Greek": "el", "Swedish": "sv",
    "Norwegian": "no", "Danish": "da", "Finnish": "fi", "Polish": "pl",
    "Czech": "cs", "Hungarian": "hu", "Romanian": "ro", "Slovak": "sk",
    "Ukrainian": "uk", "Bulgarian": "bg", "Russian": "ru",

    "Chinese (Simplified)": "zh", "Chinese (Traditional)": "zh-TW",
    "Japanese": "ja", "Korean": "ko", "Thai": "th", "Vietnamese": "vi",
    "Indonesian": "id", "Malay": "ms", "Filipino": "tl",

    "Arabic": "ar", "Hebrew": "he", "Turkish": "tr", "Persian": "fa",

    "Swahili": "sw", "Zulu": "zu", "Afrikaans": "af",

    "Latin": "la", "Esperanto": "eo"
}

# 🔁 Translation Function
def translate_text(input_lang_name, output_lang_name, text):
    if not text.strip():
        return "⚠️ Please enter text to translate."

    try:
        input_code = languages.get(input_lang_name)
        output_code = languages.get(output_lang_name)

        if not input_code or not output_code:
            return "❌ Invalid language selection."

        url = (
            "https://api.mymemory.translated.net/get?"
            f"q={urllib.parse.quote(text)}&langpair={input_code}|{output_code}"
        )

        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())

            if data.get("responseStatus") == 200:
                return data["responseData"]["translatedText"]
            else:
                return "❌ Translation API error."

    except urllib.error.URLError:
        return "🌐 Network error. Check your internet."
    except Exception as e:
        return f"❌ Error: {str(e)}"


# 🔄 Swap Function
def swap_languages(input_lang, output_lang):
    if input_lang == "Auto Detect":
        return output_lang, "English"
    return output_lang, input_lang


# 🧹 Clear Function
def clear_text():
    return "", ""


# 📋 Language list
lang_names = list(languages.keys())

# 🎨 UI
with gr.Blocks(title="🌍 Language Translator", theme=gr.themes.Soft()) as demo:

    gr.Markdown("# 🌍 Language Translator")
    gr.Markdown("### Translate text between 50+ languages instantly")

    with gr.Row():
        input_lang = gr.Dropdown(lang_names, value="Auto Detect", label="Input Language")
        output_lang = gr.Dropdown(lang_names, value="Tamil", label="Output Language")

    with gr.Row():
        swap_btn = gr.Button("🔄 Swap")
        clear_btn = gr.Button("🧹 Clear")

    input_text = gr.Textbox(
        lines=6,
        placeholder="Enter text to translate...",
        label="Input Text"
    )

    translate_btn = gr.Button("🚀 Translate", variant="primary")

    output_text = gr.Textbox(
        lines=6,
        label="Translated Text",
        interactive=False
    )

    # 🔗 Actions
    translate_btn.click(
        fn=translate_text,
        inputs=[input_lang, output_lang, input_text],
        outputs=output_text
    )

    swap_btn.click(
        fn=swap_languages,
        inputs=[input_lang, output_lang],
        outputs=[input_lang, output_lang]
    )

    clear_btn.click(
        fn=clear_text,
        inputs=[],
        outputs=[input_text, output_text]
    )

# 🌐 Launch
demo.launch(share=True)
