import os
import subprocess
import sys

def convert_vob_to_mp4(input_folder):
    # Output-Ordner erstellen
    output_folder = os.path.join(input_folder, "Output")
    os.makedirs(output_folder, exist_ok=True)

    # Alle Dateien im Ordner durchgehen
    for filename in os.listdir(input_folder):
        if filename.lower().endswith(".vob"):
            input_path = os.path.join(input_folder, filename)

            # Dateiname ohne Endung
            base_name = os.path.splitext(filename)[0]
            output_filename = base_name + ".mp4"
            output_path = os.path.join(output_folder, output_filename)

            print(f"Konvertiere: {filename} -> {output_filename}")

            # ffmpeg Befehl
            cmd = [
                "ffmpeg",
                "-i", input_path,
                "-c:v", "copy",
                "-c:a", "copy",
                output_path
            ]

            # Befehl ausführen
            subprocess.run(cmd)

    print("Fertig!")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Bitte Ordnerpfad angeben!")
        print("Beispiel: python script.py C:\\Videos")
    else:
        folder_path = sys.argv[1]
        convert_vob_to_mp4(folder_path)
