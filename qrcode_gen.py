import qrcode
from pathlib import Path
import os
import requests
from bs4 import BeautifulSoup as bs
import re

class QRCodeGenerator():
    def __init__(self, output_folder_name):
        current_dir = Path(__file__).parent
        self.out_dir = current_dir / output_folder_name

        if not self.out_dir.exists():
            os.mkdir(self.out_dir)

    # Generates the QR code and returns the path to it
    def generate_qr_code(self, input_text):
        img = qrcode.make(input_text)
        filename = self._get_page_title(input_text)
        
        img_path = self.out_dir / (filename+'.png')
        img.save(img_path)

        # Return img_path
        return img_path

    # Gets the title of the target webpage
    # This checks if the entered text is a URL or not and if gets the title of the webpage if so.
    def _get_page_title(self, input_text):
        # Try to send request to web page. If it's not valid or response is invalid, just return the text
        try:
            # If the URL doesn't start with HTTP, assume that it is meant to.
            if not input_text.startswith("http"):
                input_text = "http://" + input_text
            r = requests.get(input_text)
            r.raise_for_status()
        except Exception:
            return self._sanitize_filename(input_text)

        soup = bs(r.text, "html.parser")

        # Check title tag first, then h1 tag, and finally just return the URL if nothing
        title = soup.find("title").text
        if not title: title = soup.find("h1").text
        if not title: title = input_text

        return self._sanitize_filename(title)

    # Takes a filename and makes sure it doesn't have any invalid characters
    def _sanitize_filename(self, filename):
        # If the filename is just the URL, chop off the http because it's ugly
        filename = re.sub(r"^https?://", "", filename) # Replace http:// or https:// with nothing

        # Replace invalid characters with underscores
        filename = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', filename)

        # Collapse multiple underscores to look nicer
        filename = re.sub(r'_+', '_', filename)

        return filename