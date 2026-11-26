import os
import zipfile

def package_project(output_zip="DIP_Traffic_Sign_Project_Submission.zip"):
    print(f"Creating clean, professional project submission package: {output_zip}...")
    
    # Only the final required deliverables:
    include_files = [
        "app.py",
        "Project_Report.docx",
        "Presentation_Slides.pptx",
        "Presentation_Guide.md",
        "benchmark_results.csv",
        "run_cli_benchmark.py",
        "requirements.txt",
        "packages.txt",
        ".python-version",
        "README.md"
    ]
    
    include_dirs = [
        "pipeline",
        "sample_data",
        "screenshots"
    ]
    
    # Remove existing zip if present
    if os.path.exists(output_zip):
        os.remove(output_zip)
    
    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        # Add root files
        for f in include_files:
            if os.path.exists(f):
                zipf.write(f, arcname=f)
                print(f"  + Added: {f}")
        
        # Add directories
        for d in include_dirs:
            if os.path.exists(d):
                for root, _, files in os.walk(d):
                    for file in files:
                        if not file.endswith('.pyc') and not '__pycache__' in root:
                            file_path = os.path.join(root, file)
                            arcname = os.path.relpath(file_path, ".")
                            zipf.write(file_path, arcname=arcname)
                print(f"  + Added directory: {d}/")

    size_mb = os.path.getsize(output_zip) / (1024 * 1024)
    print(f"\n[✓] Clean submission package successfully generated: {output_zip} ({size_mb:.2f} MB)")

if __name__ == "__main__":
    package_project()
