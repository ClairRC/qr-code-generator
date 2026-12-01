from ui import UI
from qrcode_gen import QRCodeGenerator

OUT_FOLDER = "images"

def main():
    gen = QRCodeGenerator(OUT_FOLDER)
    ui = None

    # Submission function
    def handle_generation(text):
        path = gen.generate_qr_code(text)
        ui.add_image_row(path)

    ui = UI(handle_generation)
    ui.load_images(gen.out_dir)
    ui.mainloop()

if __name__ == "__main__":
    main()