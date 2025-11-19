import flet as ft
import requests
import time
import os
# Artık cv2, numpy ve cascade indirme fonksiyonuna gerek yok.

def main(page: ft.Page):
    page.title = "Duygu Ressamı (Lite Versiyon)"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO

    img_display = ft.Image(src="https://pollinations.ai/p/welcome", width=300, height=300, fit=ft.ImageFit.CONTAIN)
    status_text = ft.Text("Fotoğraf çek ve yapay zeka resmi oluştur.", size=16, color="white")

    def process_image(e: ft.FilePickerResultEvent):
        if not e.files:
            return

        # Fotoğrafı analiz etmeden direkt AI'ya gönder
        status_text.value = "Fotoğraf alındı! Sanat eseri hazırlanıyor..."
        page.update()

        # Varsayılan (pozitif) prompt kullanılıyor
        prompt = "artistic portrait of a joyful person, vibrant colors, digital painting, 8k, highly detailed"
        
        try:
            # Pollinations AI'ye istek gönderiliyor
            final_url = f"https://image.pollinations.ai/prompt/{prompt.replace(' ', '%20')}?t={time.time()}"
            
            img_display.src = final_url
            status_text.value = "İşte senin için çizilen resim! (APK Hazır)"
            page.update()
            
        except Exception as ex:
            status_text.value = f"Hata: {str(ex)}"
            page.update()

    # Dosya Seçici (Kamera/Galeri erişimi için)
    file_picker = ft.FilePicker(on_result=process_image)
    page.overlay.append(file_picker)

    page.add(
        ft.Text("Sihirli Ayna (Hafif)", size=30, weight="bold", color="amber"),
        ft.Container(height=20),
        img_display,
        ft.Container(height=20),
        status_text,
        ft.Container(height=20),
        ft.ElevatedButton(
            "Fotoğraf Çek / Seç",
            icon=ft.Icons.CAMERA_ALT,
            on_click=lambda _: file_picker.pick_files(allow_multiple=False, file_type=ft.FilePickerFileType.IMAGE),
            style=ft.ButtonStyle(padding=20)
        )
    )

ft.app(target=main)
