import ollama
from django.shortcuts import render
from django.http import HttpResponse
from django.template.loader import render_to_string

chat_history = []

def chat_view(request):
    if request.method == "POST":
        user_input = request.POST.get("message")
        
        # Format messages for ollama
        formatted_messages = [
            {"role": msg["role"], "content": msg["message"]} 
            for msg in chat_history
        ]
        formatted_messages.append({"role": "user", "content": user_input})
        
        # Make API call
        response = ollama.chat(model="llama3.1", messages=formatted_messages)
        bot_message = response["message"]["content"]
        
        # Update chat history
        chat_history.append({"role": "user", "message": user_input})
        chat_history.append({"role": "assistant", "message": bot_message})
        
        # Return only the new messages as HTML
        new_messages_html = render_to_string(
            "chat_messages.html",
            {"messages": [
                {"role": "user", "message": user_input},
                {"role": "assistant", "message": bot_message}
            ]}
        )
        return HttpResponse(new_messages_html)

    return render(request, "chat.html", {"chat_history": chat_history})
