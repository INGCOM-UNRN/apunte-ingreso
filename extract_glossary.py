import os
import re

def extract_glossary_terms():
    # Directorios a ignorar
    ignore_dirs = {'.git', '.venv', '_build', '.ipynb_checkpoints', 'node_modules', '__pycache__'}
    
    # Patrones para detectar inicio y fin de glosario
    # Detecta ```{glossary} o :::{glossary}
    start_pattern = re.compile(r"^\s*(```|:::)\s*\{glossary\}")
    
    markdown_files = []
    
    # 1. Recolectar archivos .md
    for root, dirs, files in os.walk("."):
        # Filtrar directorios ignorados en el lugar para no descender en ellos
        dirs[:] = [d for d in dirs if d not in ignore_dirs and not d.startswith('.')]
        
        for file in files:
            if file.endswith(".md"):
                markdown_files.append(os.path.join(root, file))
    
    markdown_files.sort()
    
    # 2. Procesar cada archivo
    for file_path in markdown_files:
        terms = []
        in_glossary = False
        glossary_marker = None # Para saber si buscar ``` o ::: de cierre
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            for i, line in enumerate(lines):
                stripped_line = line.strip()
                
                # Detectar inicio
                if not in_glossary:
                    match = start_pattern.match(stripped_line)
                    if match:
                        in_glossary = True
                        glossary_marker = match.group(1) # '```' o ':::'
                        continue
                
                # Detectar fin y extracción de términos
                else:
                    # Detectar fin del bloque (mismo marcador que el inicio)
                    if stripped_line.startswith(glossary_marker) and len(stripped_line) >= 3:
                        in_glossary = False
                        glossary_marker = None
                        continue
                        
                    # Lógica de extracción:
                    # Si la línea actual empieza con ':', la línea ANTERIOR (no vacía) es el término.
                    if stripped_line.startswith(":"):
                        # Buscar hacia atrás la línea del término
                        prev_idx = i - 1
                        while prev_idx >= 0:
                            candidate = lines[prev_idx].strip()
                            # Si encontramos el inicio del bloque, paramos
                            if candidate.startswith(glossary_marker) and '{glossary}' in candidate:
                                break
                            
                            # Si encontramos texto, ese es el término
                            if candidate:
                                terms.append(candidate)
                                break
                            
                            # Si es línea vacía, seguimos buscando hacia atrás (aunque usualmente es la inmediata anterior)
                            prev_idx -= 1
                            
            # 3. Imprimir resultados del archivo si se encontraron términos
            if terms:
                # Usar os.path.basename para mostrar solo el nombre del archivo, o file_path para ruta completa
                print(f"# {os.path.basename(file_path)}")
                for term in terms:
                    print("{term}", end="")
                    print(f"`{term}`")
                # Línea vacía entre archivos para legibilidad (opcional, pero buena práctica)
                print() 
                
        except Exception as e:
            print(f"Error leyendo {file_path}: {e}")

if __name__ == "__main__":
    extract_glossary_terms()
