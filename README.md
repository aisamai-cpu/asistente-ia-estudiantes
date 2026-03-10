 # 🎓 Asistente IA para Estudiantes

Asistente de inteligencia artificial local orientado a estudiantes, capaz de procesar documentos PDF y mantener conversaciones en lenguaje natural. Todo corre directamente en tu computador, sin internet ni costos de API.

## 🚀 ¿Qué hace?

- Sube cualquier PDF y hazle preguntas sobre su contenido
- Chatea con la IA como si fuera un tutor personal
- Funciona 100% local, sin depender de servicios externos

## 🛠️ Tecnologías utilizadas

- **Python** → lenguaje principal del proyecto
- **Ollama + Llama 3.1** → modelo de IA de Meta corriendo localmente
- **Gradio** → interfaz web simple e interactiva
- **PyMuPDF** → extracción de texto desde archivos PDF

## 📦 Instalación

1. Clona el repositorio:
```
   git clone https://github.com/aisamai-cpu/asistente-ia-estudiantes.git
```

2. Instala las dependencias:
```
   pip install gradio pymupdf ollama
```

3. Instala Ollama desde [ollama.com](https://ollama.com) y descarga el modelo:
```
   ollama pull llama3.1
```

4. Ejecuta la app:
```
   python app.py
```

5. Abre tu navegador en `http://127.0.0.1:7860`

## ⚠️ Limitaciones

- El modelo procesa los primeros 3000 caracteres del PDF debido a limitaciones de hardware local
- La velocidad de respuesta depende de las especificaciones del equipo

## 🔮 Próximas mejoras

- Integración con NVIDIA NIM para mayor velocidad
- Soporte para documentos más largos
- Historial de conversaciones guardado
