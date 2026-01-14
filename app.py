import flet as ft
from groq import Groq

# -----------------------------------------------------------
# AAPKI API KEY
# -----------------------------------------------------------
API_KEY = ""

def main(page: ft.Page):
    page.title = "Mera Personal AI"
    page.theme_mode = "dark"
    page.padding = 20

    # Icon ka Path (Agar pichli baar set kiya tha toh rehne do, warna hata do)
    # page.window_icon = r"C:\Users\Zeel Patel\Desktop\MyPersonalAI\assets\icon.png"

    # 1. AI Connection
    try:
        client = Groq(api_key=API_KEY)
    except:
        print("API Key Error")

    # 2. Chat Area
    chat_box = ft.ListView(expand=True, spacing=10, auto_scroll=True)

    # 3. Message Logic
    def send_click(e):
        user_msg = txt_input.value
        if not user_msg:
            return

        chat_box.controls.append(
            ft.Row([
                ft.Container(
                    content=ft.Text(user_msg, color="white"),
                    bgcolor="blue",
                    padding=10,
                    border_radius=10
                )
            ], alignment="end")
        )
        txt_input.value = ""
        page.update()

        try:
            chat = client.chat.completions.create(
                messages=[{"role": "user", "content": user_msg}],
                model="llama-3.3-70b-versatile",
            )
            reply = chat.choices[0].message.content
            
            chat_box.controls.append(
                ft.Row([
                    ft.Container(
                        content=ft.Markdown(reply),
                        bgcolor="grey",
                        padding=10,
                        border_radius=10,
                        width=300
                    )
                ], alignment="start")
            )
        except Exception as err:
            chat_box.controls.append(ft.Text(f"Error: {err}", color="red"))
        
        page.update()

    # 4. Input & Button
    txt_input = ft.TextField(hint_text="Sawal pucho...", expand=True, on_submit=send_click)
    btn_send = ft.ElevatedButton("Send", on_click=send_click)

    page.add(
        ft.Text("🤖 My AI Assistant", size=20, weight="bold"),
        ft.Divider(),
        chat_box,
        ft.Row([txt_input, btn_send])
    )

# --- YAHAN FIX KIYA HAI ---
# view=ft.AppView.WEB_BROWSER (Ye naya tareeka hai)
ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8550, host="0.0.0.0")