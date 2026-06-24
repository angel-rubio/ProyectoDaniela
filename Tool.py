import os
from enum import Enum
from typing import List, Set
from PyPDF2 import PdfReader, PdfWriter

class EXT(Enum):
    PDF:str = ".pdf"
    JPG:str = ".jpg"
    JPEG:str = ".jpeg"
    PNG:str = ".png"

class Tool():
    """Herramientas utilizadas para diferentes validaciones"""
    
    def __init__(self):
        pass

    def _verificaPDFvalido(self, ruta_archivo:str, ext:EXT=EXT.PDF) -> None:
        """Se verifica que el archivo exista"""
        
        if not isinstance(ruta_archivo, str):
            raise ValueError(f"Ruta de Archivo inválida")
        if not os.path.isfile(ruta_archivo):
            raise FileNotFoundError(f"No se encontró el archivo: {ruta_archivo}")
        if not ruta_archivo.lower().endswith(ext.value):
            raise ValueError(f"El archivo especificado no tiene la extensión {ext.value}: {ruta_archivo}")

    def _verificaFolderDestino(self, ruta_destino:str) -> None:
        """Verifica si existe un folder, de lo contrario, lo crea"""

        if not os.path.exists(ruta_destino):
            os.makedirs(ruta_destino)

    def _escondeExtension(self, ruta:str) -> str:
        nombre, _ = os.path.splitext(ruta)
        return nombre

    def _verificaRangoPaginasPDFvalido(self, ruta_archivo:str, pagInicio:int, pagFinal:int, totalPags:int) -> None:
        """Verifica que el archivo PDF tenga el rango de páginas especificado"""

        self._verificaPDFvalido(ruta_archivo)
        if pagInicio<1 or pagFinal>totalPags or pagInicio>pagFinal:
            raise ValueError(f"Rango inválido: {pagInicio}-{pagFinal}. El documento tiene {totalPags} páginas.")
