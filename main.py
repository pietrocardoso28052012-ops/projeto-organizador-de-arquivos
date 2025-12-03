from pathlib import Path
from datetime import datetime
import shutil

#uso do date time
agora = datetime.now()

#arquivos da pasta zip
shutil.unpack_archive('organizador.zip','arquivos')
pasta_arq = Path('arquivos')
#pastas que vão ser usadas
registro_log = Path('registro.log')
pasta_organizador = Path('organizador')
pasta_png = Path('organizador/Pasta_png')
pasta_jpg = Path('organizador/Pasta_jpeg')
pasta_txt = Path('organizador/pasta_txt')
pasta_xlsx = Path('organizador/pasta_xlsx')
pasta_docx = Path('organizador/pasta.docx')
pasta_pdf = Path('organizador/pasta_pdf')
#criando todas as pastas
registro_log.touch(exist_ok=True)
pasta_organizador.mkdir(exist_ok=True)
pasta_png.mkdir(exist_ok=True)
pasta_jpg.mkdir(exist_ok=True)
pasta_txt.mkdir(exist_ok=True)
pasta_xlsx.mkdir(exist_ok=True)
pasta_docx.mkdir(exist_ok=True)
pasta_pdf.mkdir(exist_ok=True)
#movendo cada arquivo para sua pasta dividido por tipo de arquivo
for arq in pasta_arq.glob('*png'):
    shutil.copy2(arq,pasta_png)
    with open('registro.log','a',encoding='utf-8') as arquivo:
            arquivo.write(f'O arquivo ({arq}) arquivo foi movido para pasta_png em {agora.strftime ('%d/%m/%y as %H:%M')} \n\n')

for arq in pasta_arq.glob('*jpg'):
    shutil.copy2(arq,pasta_jpg)
    with open('registro.log','a',encoding='utf-8') as arquivo:
        arquivo.write(f'O arquivo ({arq}) foi movido para pasta_jpg em {agora.strftime ('%d/%m/%y as %H:%M')} \n\n')

for arq in pasta_arq.glob('*txt'):
    shutil.copy2(arq,pasta_txt)
    with open('registro.log','a',encoding='utf-8') as arquivo:
            arquivo.write(f'O arquivo ({arq}) foi movido para pasta_txt em {agora.strftime ('%d/%m/%y as %H:%M')} \n\n')

for arq in pasta_arq.glob('*xlsx'):
    shutil.copy2(arq,pasta_xlsx)
    with open('registro.log','a',encoding='utf-8') as arquivo:
            arquivo.write(f'O arquivo ({arq}) foi movido para pasta_xlsx em {agora.strftime ('%d/%m/%y as %H:%M')} \n\n')

for arq in pasta_arq.glob('*docx'):
    shutil.copy2(arq,pasta_docx)
    with open('registro.log','a',encoding='utf-8') as arquivo:
        arquivo.write(f'O arquivo ({arq}) foi movido para pasta_docx em {agora.strftime ('%d/%m/%y as %H:%M')} \n\n')

for arq in pasta_arq.glob('*pdf'):
    shutil.copy2(arq,pasta_pdf)
    with open('registro.log','a',encoding='utf-8') as arquivo:
         arquivo.write(f'O arquivo ({arq}) foi movido para pasta_pdf em {agora.strftime ('%d/%m/%y as %H:%M')} \n\n')
