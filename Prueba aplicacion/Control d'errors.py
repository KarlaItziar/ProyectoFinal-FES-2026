## importar les llibreries necessàries ##
from pathlib import Path                                     ## per treballar amb rutes
from tkinter import filedialog, messagebox                   ## avisos i finestra de desar
from utils.lib4 import *                                     ## funcions que ja existeixen

def estaComprimit(archivo: str):                             ## diu si l'arxiu és un MKI
    return leerArchivo(archivo)[:3] == b"MKI"                ## mira els 3 primers bytes

## Error 1: l'arxiu no existeix ##
def errorArxiu(archivo: str):                                ## rep la ruta de l'arxiu
    if not Path(archivo).is_file():                          ## si l'arxiu no existeix
        messagebox.showwarning(title='Avís', message="No es troba l'arxiu.") ## mostra l'avís
        return True                                          ## hi ha error
    return False                                             ## tot correcte

## Error 2: la carpeta de guardat no existeix ##
def errorCarpeta(carpeta: str):                              ## rep la carpeta de guardat
    if not Path(carpeta).is_dir():                           ## si la carpeta no existeix
        messagebox.showwarning(title='Avís', message='Selecciona una ruta de sortida vàlida.') ## mostra l'avís
        return True                                          ## hi ha error
    return False                                             ## tot correcte

## Error 3 (només en comprimir): l'arxiu ja està comprimit ##
def errorJaComprimit(archivo: str):                          ## rep la ruta de l'arxiu
    if estaComprimit(archivo):                               ## si ja és un MKI
        messagebox.showwarning(title='Avís', message="L'arxiu ja està comprimit.") ## mostra l'avís
        return True                                          ## hi ha error
    return False                                             ## tot correcte

## Error 3 (només en descomprimir): l'arxiu no està comprimit ##
def errorNoComprimit(archivo: str):                          ## rep la ruta de l'arxiu
    if not estaComprimit(archivo):                           ## si no és un MKI
        messagebox.showwarning(title='Avís', message='Selecciona un arxiu en format MKI.') ## mostra l'avís
        return True                                          ## hi ha error
    return False                                             ## tot correcte

## Error 4: ja existeix un arxiu amb el mateix nom ##
def errorNomRepetit(desti: str):                             ## retorna una ruta lliure o None
    original = Path(desti)                                   ## guarda la ruta de partida
    while Path(desti).exists():                              ## mentre el nom estigui ocupat
        resposta = messagebox.askyesnocancel(                ## pregunta amb tres botons
            title='Avís',                                    ## títol de la finestra
            message='Ja existeix un arxiu amb el mateix nom.\nSí: conservar-lo amb un número.\nNo: canviar el nom.') ## text de la pregunta

        if resposta is None:                                 ## si l'usuari cancel·la
            return                                           ## s'atura i retorna None

        if resposta:                                         ## si respon Sí
            numero = 1                                       ## comptador
            while Path(desti).exists():                      ## busca un número lliure
                desti = str(original.with_name(original.stem + ' (' + str(numero) + ')' + original.suffix)) ## crea "nom (n).extensió"
                numero += 1                                  ## següent número
        else:                                                ## si respon No
            desti = filedialog.asksaveasfilename(title='Canviar el nom', initialdir=str(original.parent), ## obre 'Desar com'
                                                 initialfile=original.name, confirmoverwrite=False) ## proposa el nom actual
            if not desti:                                    ## si tanca la finestra
                return                                       ## s'atura
            if original.suffix == '.MKI' and not desti.endswith('.MKI'): ## si falta .MKI en comprimir
                desti += '.MKI'                              ## afegeix l'extensió
    return desti                                             ## retorna la ruta final