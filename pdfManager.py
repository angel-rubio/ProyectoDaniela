from Tool import *

class PDFmanager(Tool):
    """Herramienta para manipular archivos PDF"""

    def __init__(self):
        super().__init__()
    
    def extraerPaginas_PDF(self, pathEntrada:str, pathSalida:str, paginas:List[int]) -> List:
        """Toma un archivo PDF y extrae las páginas seleccionadas"""

        super()._verificaPDFvalido(pathEntrada)
        super()._verificaFolderDestino(pathSalida)

        reader = PdfReader(pathEntrada)
        totalPags:int = len(reader.pages)
        nombreArchivo = super()._escondeExtension(os.path.basename(pathEntrada))

        archivos = []
        pags = set(paginas)
        for numPag in pags:
            if 1 <= numPag <= totalPags:
                writer = PdfWriter()

                writer.add_page(reader.pages[numPag - 1])
                nombreFinal = f"{nombreArchivo}_pag{numPag}" + EXT.PDF.value
                rutaSalida = os.path.join(pathSalida, nombreFinal)

                with open(rutaSalida, "wb") as f:
                    writer.write(f)
                archivos.append(nombreFinal)
            else:
                raise ValueError(f"La página {numPag} no existe en el documento.")
        return archivos
    
    def extraerRangos_PDF(self, pathEntrada:str, pathSalida:str, inicio:int, fin:int) -> None:
        """Toma un archivo PDF y genera un nuevo archivo con las páginas seleccionadas"""

        super()._verificaPDFvalido(pathEntrada)
        super()._verificaFolderDestino(pathSalida)

        reader = PdfReader(pathEntrada)
        totalPags:int = len(reader.pages)
        nombreArchivo = super()._escondeExtension(os.path.basename(pathEntrada))

        super()._verificaRangoPaginasPDFvalido(pathEntrada, inicio, fin, totalPags)

        writer = PdfWriter()
        for numPag in range(inicio, fin+1):
            writer.add_page(reader.pages[numPag - 1])
        
        nombreFinal = f"{nombreArchivo}_pags{inicio}-{fin}" + EXT.PDF.value
        rutaSalida = os.path.join(pathSalida, nombreFinal)

        with open(rutaSalida, "wb") as f:
            writer.write(f)

        return nombreFinal

    def unir_PDF(self, pathSalida:str, nombreFinal:str, *pathEntrada:str) -> None:
        """Toma archivos PDF y los une en uno solo"""

        super()._verificaFolderDestino(pathSalida)
        if len(pathEntrada)<2:
            raise ValueError("Se requiere más de un archivo PDF para unir")
        
        writer = PdfWriter()
        for path in pathEntrada:
            super()._verificaPDFvalido(path)
            reader = PdfReader(path)

            for pag in reader.pages:
                writer.add_page(pag)

        if nombreFinal.lower().endswith(EXT.PDF.value):
            nombreFinal = super()._escondeExtension(nombreFinal)
        
        rutaSalida:str = os.path.join(pathSalida, nombreFinal + EXT.PDF.value)
        with open(rutaSalida, "wb") as f:
            writer.write(f)

        return nombreFinal
    
    def remuevePagina_PDF(self, pathEntrada:str, pathSalida:str, paginas:List[int]) -> None:
        """Toma un archivo PDF y elimina las páginas especificadas"""

        super()._verificaPDFvalido(pathEntrada)
        super()._verificaFolderDestino(pathSalida)

        reader = PdfReader(pathEntrada)
        totalPags:int = len(reader.pages)
        nombreArchivo:str = super()._escondeExtension(os.path.basename(pathEntrada))

        pags:Set = set(paginas)
        pagsValidas = [pag for pag in pags if 1 <= pag <= totalPags]
        if len(pagsValidas) == totalPags:
            raise ValueError("No es posible eliminar todas las páginas del PDF")
        
        writer = PdfWriter()
        for numPag in range(1, totalPags+1):
            if numPag not in pags:
                writer.add_page(reader.pages[numPag - 1])
        
        nombreFinal = f"{nombreArchivo}_removido" + EXT.PDF.value
        rutaSalida = os.path.join(pathSalida, nombreFinal)
        with open(rutaSalida, "wb") as f:
            writer.write(f)
        
        return nombreFinal
