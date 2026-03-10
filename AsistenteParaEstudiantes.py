import gradio as gr
import fitz  # pymupdf
import ollama

# Función para extraer texto de un PDF
def extraer_texto_pdf(archivo):
    if archivo is None:
        return ""
    doc = fitz.open(archivo)
    texto = ""
    for pagina in doc:
        texto += pagina.get_text()
    return texto

# Función principal del chat
def chat(mensaje, historial, archivo):
    contexto = ""
    if archivo is not None:
        contexto = extraer_texto_pdf(archivo)
        contexto = f"El estudiante subió un PDF con este contenido:\n{contexto[:3000]}\n\n"

    historial_ollama = []
    for h in historial:
        historial_ollama.append({"role": "user", "content": h["content"] if isinstance(h, dict) else h[0]})
        historial_ollama.append({"role": "assistant", "content": h["content"] if isinstance(h, dict) else h[1]})

    historial_ollama.append({"role": "user", "content": contexto + mensaje})

    respuesta = ollama.chat(
        model="llama3.1",
        messages=historial_ollama
    )

    return respuesta["message"]["content"]

# Interfaz con Gradio
with gr.Blocks(title="Asistente IA para Estudiantes") as app:
    gr.Markdown("# 🎓 Asistente IA para Estudiantes")
    gr.Markdown("Sube un PDF y hazle preguntas, o simplemente chatea con el asistente.")
    
    with gr.Row():
        archivo_pdf = gr.File(label="📄 Sube tu PDF aquí", file_types=[".pdf"])
    
    chatbot = gr.ChatInterface(
        fn=chat,
        additional_inputs=[archivo_pdf],
        chatbot=gr.Chatbot(height=400),
        textbox=gr.Textbox(placeholder="Escribe tu pregunta aquí...", label="Tu mensaje"),
    )

app.launch()