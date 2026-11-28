from pathlib import Path
import zipfile
folder=Path(__file__).parent
out=folder.parent/'Hunter_Project_iPhone.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for p in folder.iterdir():
        if p.is_file() and p.name!='build_app.py': z.write(p,p.name)
print('Создан архив:',out)
