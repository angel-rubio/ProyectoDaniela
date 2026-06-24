from Tool import *
import fitz
from PIL import Image

class ImageManager(Tool):
    """Herramienta para manipular y convertir imágenes"""

    def __init__(self):
        super().__init__()
    
    def convertir_PDF_img(self, pathEntrada:str, pathSalida:str, paginas:List[int]=None, dpi:int=200, ancho:int=1275, alto:int=1650, ext:EXT=EXT.JPG) -> List[int]:
        """Convierte las páginas de un archivo PDF a imagen"""

        super()._verificaPDFvalido(pathEntrada)
        super()._verificaFolderDestino(pathSalida)

        archivos = []
        doc = fitz.open(pathEntrada)
        totalPags:int = len(doc)
        nombreArchivo:str = super()._escondeExtension(os.path.basename(pathEntrada))

        pags:List[int] = paginas if paginas else list(range(1, totalPags+1))
        for numPag in pags:
            if 1 <= numPag <= totalPags:
                pag:fitz.Page = doc.load_page(numPag - 1)

                origDim = pag.rect
                scaleWidth:float = ancho / origDim.width
                scaleHeight:float = alto / origDim.height

                matriz:fitz.Matrix = fitz.Matrix(scaleWidth, scaleHeight)
                pix:fitz.Pixmap = pag.get_pixmap(matrix=matriz)

                nombreFinal:str = f"{nombreArchivo}_pag{numPag}" + ext.value
                rutaSalida:str = os.path.join(pathSalida, nombreFinal)

                pix.set_dpi(dpi, dpi)
                pix.save(rutaSalida)

                archivos.append(nombreFinal)
            else:
                raise ValueError(f"La página {numPag} no existe en el documento.")
        doc.close()
        return archivos
    
    def convertir_img_PDF(self, pathEntrada:List[str], pathSalida:str, nombreFinal:str) -> None:
        """Convierte imágenes en archivos PDF"""

        if not pathEntrada:
            raise ValueError("Se requiere al menos una imagen para convertir.")
        super()._verificaFolderDestino(pathSalida)

        imagen = Image.open(pathEntrada[0]).convert("RGB")

        imagenesRestantes: List = []
        for ruta in pathEntrada:
            if not os.path.isfile(ruta):
                raise FileNotFoundError(f"No se encontró la imagen: {ruta}")
            imagenesRestantes.append(Image.open(ruta).convert("RGB"))
        
        if nombreFinal.lower().endswith(EXT.PDF.value):
            nombreFinal = super()._escondeExtension(nombreFinal)

        rutaSalida:str = os.path.join(pathSalida, nombreFinal + EXT.PDF.value)
        imagen.save(rutaSalida, EXT.PDF.value[1:], append_images= imagenesRestantes, resolution=100.0)

        return nombreFinal
