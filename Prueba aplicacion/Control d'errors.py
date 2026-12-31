## importar les llibreries necessàries ##
from pathlib import Path                          ## per treballar amb rutes
from tkinter import filedialog, messagebox        ## finestres d'avís i de "Desar com"
from utils.lib4 import *                          ## funcions que ja existeixen

def estaComprimit(arxiu: str):
    dades = leerArchivo(arxiu)                  ## llegeix l'arxiu en binari
    return dades[:3] == b"MKI"                    ## True si els 3 primers bytes són MKI

def validar(arxiu: str, carpeta: str, mode: str):   ## retorna la ruta on guardar, o None si hi ha error

    if mode != 'Comprimir' and mode != 'Descomprimir':                      ## cap opció vàlida
        messagebox.showerror(title='Avís', message='Tria una de les opcions')
        return                                                              ## surt i retorna None

    if not Path(arxiu).is_file():                                         ## l'arxiu no existeix
        messagebox.showerror(title='Error', message="No es troba l'arxiu")
        return

    if not Path(carpeta).is_dir():                                          ## la carpeta no existeix
        messagebox.showerror(title='Error', message='Selecciona una ruta de sortida vàlida')
        return

    ## Comprimir ##
    if mode == 'Comprimir':
        if estaComprimit(arxiu):                                         ## ja és un MKI
            messagebox.showerror(title='Error', message="L'arxiu ja està comprimit")
            return
        nom = Path(arxiu).stem + '.MKI'                                ## mateix nom, extensió .MKI

    ## Descomprimir ##
    else:
        if not estaComprimit(arxiu):                                     ## no és un MKI
            messagebox.showerror(title='Error', message='No s’ha pogut descomprimir, selecciona un arxiu en format MKI')
            return
        nom, taula, dades = llegir_MKI(arxiu)                          ## ens interessa el nom original
        nom = Path(nom).name                                          ## treu carpetes del nom, per seguretat

    desti = carpeta + '/' + nom                                        ## ruta completa de sortida

    ## Arxiu repetit ##
    while Path(desti).exists():                                           ## mentre el nom estigui ocupat
        resposta = messagebox.askyesnocancel(                              ## True, False o None
            title='Avís',
            message='Ja existeix un arxiu amb el mateix nom.\nSí: conservar-lo amb un número.\nNo: canviar el nom.')

        if resposta is None:                                               ## Cancel·lar
            return

        if resposta:                                                       ## Sí: afegir número
            comptador = 1                                                      ## comptador
            while Path(desti).exists():                                   ## busca un número lliure
                desti = carpeta + '/' + Path(nom).stem + ' (' + str(comptador) + ')' + Path(nom).suffix
                comptador += 1                                                 ## següent número
        else:                                                               ## No: canviar el nom
            desti = filedialog.asksaveasfilename(title='Canviar el nom', initialdir=carpeta,
                                                   initialfile=nom, confirmoverwrite=False)
            if not desti:                                                 ## ha tancat la finestra
                return
            if mode == 'Comprimir' and not desti.endswith('.MKI'):        ## falta l'extensió
                desti += '.MKI'                                           ## l'afegeix

    return desti                                                          ## tot correcte