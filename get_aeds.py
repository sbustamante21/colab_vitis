import os
import re

# Nombre del archivo de salida
output_file = "tabla_aed_final.tsv"

print("Iniciando extracción de AED...")

with open(output_file, "w") as f_out:
    # Escribimos el encabezado de la tabla
    f_out.write("Genoma\tAED\n")
    
    # Buscamos todos los archivos .fasta en el directorio actual
    archivos_fasta = [f for f in os.listdir('.') if f.endswith('.fasta') or f.endswith('.fa')]
    
    for nombre_archivo in archivos_fasta:
        conteo_archivo = 0
        with open(nombre_archivo, "r") as f_in:
            for line in f_in:
                # Solo nos interesan las líneas de encabezado (que empiezan con >)
                if line.startswith(">"):
                    # Buscamos el patrón _AED_ seguido de números y puntos
                    match = re.search(r'_AED_([\d\.]+)', line)
                    if match:
                        aed_valor = match.group(1)
                        # Escribimos: NombreArchivo [TAB] ValorAED [Enter]
                        f_out.write(f"{nombre_archivo}\t{aed_valor}\n")
                        conteo_archivo += 1
        
        print(f"✅ Procesado: {nombre_archivo} ({conteo_archivo} proteínas)")

print(f"\n🚀 ¡Listo! Tabla guardada en: {output_file}")
