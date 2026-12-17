"""Genera el plan de distribución con los colores acordados y activos originales."""
from pathlib import Path
import io, json
import fitz
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image

ROOT=Path(__file__).resolve().parents[1]
for weight in ['Regular','Bold']:
    pdfmetrics.registerFont(TTFont('Manrope'+weight,str(ROOT/f'assets/Manrope-{weight}.ttf')))
styles=getSampleStyleSheet()
for key in ['Normal','BodyText']:
    styles[key].fontName='ManropeRegular';styles[key].fontSize=9;styles[key].leading=13;styles[key].spaceAfter=7
styles.add(ParagraphStyle(name='TitleCM',fontName='ManropeBold',fontSize=26,leading=30,textColor=colors.HexColor('#112B39'),spaceAfter=14))
styles.add(ParagraphStyle(name='HeadingCM',fontName='ManropeBold',fontSize=16,leading=20,textColor=colors.HexColor('#0F5C5C'),spaceBefore=10,spaceAfter=9))
styles.add(ParagraphStyle(name='SmallCM',fontName='ManropeRegular',fontSize=8,leading=11,textColor=colors.HexColor('#435769')))
styles.add(ParagraphStyle(name='WhiteCM',fontName='ManropeBold',fontSize=11,leading=15,textColor=colors.white))
P=lambda s,style='BodyText':Paragraph(s,styles[style])
logo_doc=fitz.open(stream=(ROOT/'assets/logo.svg').read_bytes(),filetype='svg')
logo=logo_doc[0].get_pixmap(matrix=fitz.Matrix(3,3),alpha=True).tobytes('png')
story=[]
bar=Table([[Image(io.BytesIO(logo),width=210,height=27)]],colWidths=[505]);bar.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#0B2836')),('LEFTPADDING',(0,0),(-1,-1),18),('TOPPADDING',(0,0),(-1,-1),18),('BOTTOMPADDING',(0,0),(-1,-1),18)]));story+=[bar,Spacer(1,28),P('Un proyecto conjunto,<br/>dos recorridos completos','TitleCM'),P('Distribución de trabajo y guía para la copia de aprendizaje','HeadingCM'),P('Movilidad Málaga-Sevilla. Referencia preparada el 17 de diciembre de 2026. Entrega indicada: 27 de enero de 2027.')]
owner_rows=[[P('EDDY<br/>Málaga<br/>Rama malaga','WhiteCM'),P('CAROL<br/>Sevilla<br/>Rama sevilla','WhiteCM'),P('AMBOS<br/>Integración<br/>Rama main','WhiteCM')]]
t=Table(owner_rows,colWidths=[168,168,169]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(0,0),colors.HexColor('#183B6B')),('BACKGROUND',(1,0),(1,0),colors.HexColor('#8B3E5B')),('BACKGROUND',(2,0),(2,0),colors.HexColor('#0F5C5C')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),14),('TOPPADDING',(0,0),(-1,-1),14),('BOTTOMPADDING',(0,0),(-1,-1),14)]));story += [Spacer(1,16),t,Spacer(1,18),P('Los dos trabajan fuentes, limpieza, EDA, indicadores, visualización, Machine Learning, pruebas y documentación. La base Python y el diseño son comunes.'),P('Esta referencia ya implementa el recorrido técnico. El reparto describe lo que cada persona reproducirá, revisará y defenderá después. No acredita contribuciones personales ya realizadas.'),P('Consulta las 22 tareas en GitHub:','HeadingCM'),P('<link href="https://github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/issues" color="#0F5C5C">github.com/EddySantanaBootcamp3/COMMALAGA-SEVILLA/issues</link>'),PageBreak()]
story += [P('Bloques por provincia','TitleCM'),P('Eddy realiza Málaga; Carol realiza Sevilla. Cada bloque tiene un resultado verificable.')]
tasks=json.loads((ROOT/'docs/tareas.json').read_text())
rows=[[P('Bloque','WhiteCM'),P('Eddy / Málaga','WhiteCM'),P('Carol / Sevilla','WhiteCM')]]
for m,s in zip(tasks[:8],tasks[8:16]):
    title=m['title'].split('] ',1)[1]
    rows.append([P(title),P(m['id']+'<br/>'+m['description'],'SmallCM'),P(s['id']+'<br/>'+s['description'],'SmallCM')])
t=Table(rows,colWidths=[105,200,200],repeatRows=1);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#0B2836')),('BACKGROUND',(1,1),(1,-1),colors.HexColor('#EDF2FC')),('BACKGROUND',(2,1),(2,-1),colors.HexColor('#FAEEF3')),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.3,colors.HexColor('#DCE7EB')),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),9)]));story +=[t,Spacer(1,12),P('Carga real','HeadingCM'),P('Málaga cubre 58 zonas y Sevilla 91, pero el motor es el mismo. Las partes más exigentes son la unidad territorial, los denominadores y la validación del ML. Revisar la carga tras las dos primeras tareas de cada uno.'),PageBreak()]
story += [P('Trabajo común e integración','TitleCM')]
rows=[[P('Responsabilidad','WhiteCM'),P('Principal / revisión','WhiteCM')]]
for t in tasks[16:]: rows.append([P(t['title'].split('] ',1)[1]),P(t['owner']+' / '+('Carol' if t['owner']=='Eddy' else 'Eddy'))])
t=Table(rows,colWidths=[330,175]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#0F5C5C')),('BACKGROUND',(0,1),(-1,-1),colors.HexColor('#EEF6F4')),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.3,colors.HexColor('#DCE7EB')),('LEFTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]));story +=[t,Spacer(1,15),P('Ciclo de trabajo','HeadingCM'),P('Elegir tarea, desarrollar en la rama provincial, ejecutar pruebas, abrir PR, revisar entre ambos e integrar en main. No hace falta que uno deje de trabajar para que avance el otro. Coordinar cambios sobre las mismas funciones comunes.'),P('Presentación: 30 minutos','HeadingCM'),P('4 min de introducción conjunta, 10 min Eddy, 10 min Carol, 2 min de cierre conjunto y 4 min de preguntas. Mostrar primero negocio, después proceso y por último código. Ensayar el cambio a la app local.'),P('Entrega y uso de esta referencia','HeadingCM'),P('Incluye pipeline, app Streamlit, instantánea real, dos notebooks ejecutados, análisis ML, tests, cobertura, manuales, presentación HTML y guion. El CSV de tareas está preparado para Jira, sin modificar el tablero existente.'),P('Destino Windows autorizado: C:\\Users\\PC\\Documents\\COMMALAGA-SEVILLA. La carpeta todavía no se ha escrito desde este entorno. El script instalar_en_windows.ps1 prepara la descarga y se detiene si ya hay archivos.'),P('Antes de entregar, ambos deben revisar diseño, teclado y zoom en el equipo real. Esta comprobación humana no se sustituye por la cobertura de tests. No hay commits diarios programados.','SmallCM')]
def footer(canvas,doc):
    canvas.setFont('ManropeRegular',8);canvas.setFillColor(colors.HexColor('#435769'));canvas.drawString(45,28,'COMMALAGA   Eddy Santana Batista y Carol');canvas.drawRightString(A4[0]-45,28,str(doc.page))
SimpleDocTemplate(str(ROOT/'docs/plan_distribucion.pdf'),pagesize=A4,title='COMMALAGA - Distribución del proyecto',author='Eddy Santana Batista y Carol',leftMargin=45,rightMargin=45,topMargin=40,bottomMargin=45).build(story,onFirstPage=footer,onLaterPages=footer)
print('PDF generado')
