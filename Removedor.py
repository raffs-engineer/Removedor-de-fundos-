import os
import tkinter as tk
from tkinter import filedialog, messagebox
# pyrefly: ignore [missing-import]
from rembg import remove
# pyrefly: ignore [missing-import]
from PIL import Image

def main():
    # Inicializa o Tkinter ocultando a janela principal
    root = tk.Tk()
    root.withdraw()

    # Exibe caixa de diálogo para escolher a imagem
    file_path = filedialog.askopenfilename(
        title="Selecione a Imagem para Remover o Fundo",
        filetypes=[
            ("Imagens", "*.png *.jpg *.jpeg *.webp *.bmp"),
            ("Todos os arquivos", "*.*")
        ]
    )

    # Se o usuário cancelar a seleção, encerra o programa
    if not file_path:
        return

    # Define o nome sugerido para o arquivo de saída
    dir_name = os.path.dirname(file_path)
    base_name = os.path.splitext(os.path.basename(file_path))[0]
    sugested_name = f"{base_name}_sem_fundo.png"

    # Exibe caixa de diálogo para salvar a imagem resultante
    save_path = filedialog.asksaveasfilename(
        title="Salvar Imagem Sem Fundo",
        initialdir=dir_name,
        initialfile=sugested_name,
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")]
    )

    # Se o usuário cancelar a gravação, encerra o programa
    if not save_path:
        return

    try:
        # Abre a imagem selecionada
        input_image = Image.open(file_path)
        
        # Remove o fundo da imagem
        output_image = remove(input_image)
        
        # Salva o resultado
        output_image.save(save_path)
        
        # Alerta de sucesso
        messagebox.showinfo("Sucesso", f"O fundo da imagem foi removido com sucesso!\nSalvo em:\n{save_path}")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro ao processar a imagem:\n{str(e)}")

if __name__ == "__main__":
    main()