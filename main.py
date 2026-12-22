# Standard library imports
import os
import pathlib

# Verbatim text constant with escaped double quotes
TEXT = "To: Marcus. From: Your future self. Do not eat the gas station sushi on Tuesday or the simulation restarts."

def main():
    # Build content with a single newline
    content = ''.join([TEXT, chr(10)])
    
    # Validate content according to rules
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed")
    
    # Determine output directories
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    paths = {pathlib.Path(output_dir)}
    
    # Best-effort also write to /output/entry.txt if different
    if output_dir != "/output":
        paths.add(pathlib.Path("/output"))
        
    final_path = None
    
    for d in paths:
        try:
            d.mkdir(parents=True, exist_ok=True)
            target = d / "entry.txt"
            target.write_text(content, encoding="utf-8")
            if str(d) == output_dir:
                final_path = target
        except Exception:
            pass
            
    # Fallback if primary dir failed
    if not final_path:
        fallback = pathlib.Path(output_dir)
        fallback.mkdir(parents=True, exist_ok=True)
        final_path = fallback / "entry.txt"
        final_path.write_text(content, encoding="utf-8")
        
    # Print output path and character count
    print(f"{final_path} {len(content)}")

if __name__ == "__main__":
    main()
