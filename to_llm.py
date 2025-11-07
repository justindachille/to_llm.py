import os
import sys
import subprocess
import pyperclip

def get_git_diff():
    try:
        diff_output = subprocess.check_output(["git", "diff", "main..."], text=True)
        if diff_output.strip():
            return (
                "Analyze these diffs and see if there are any unnecessary things I can get rid of:\n\n"
                f"{diff_output}\n\n"
            )
        return "No diffs found between this branch and main.\n\n"
    except subprocess.CalledProcessError as e:
        print("Error while getting git diff:", e)
        return "Could not retrieve diffs.\n\n"


def folders_to_xml_clipboard(include_diff=False, *paths):
    ignore_dirs = {"__pycache__", ".git", "*.egg-info"}
    ignore_files = {".DS_Store", "*.egg-info", "*.png"}

    all_documents = []
    total_files = 0
    skipped_files = 0

    print("Starting to process...")

    for path in paths:
        if os.path.isfile(path):
            file_list = [path]
            print(f"-> Processing file: {path}")
        elif os.path.isdir(path):
            file_list = []
            print(f"-> Processing directory: {path}")
            for dirpath, dirnames, filenames in os.walk(path):
                dirnames[:] = [d for d in dirnames if d not in ignore_dirs]

                for filename in filenames:
                    if filename in ignore_files:
                        skipped_files += 1
                        continue
                    file_list.append(os.path.join(dirpath, filename))
        else:
            print(f"Warning: '{path}' is not a valid file or directory. Skipping.")
            continue

        for full_path in file_list:
            relative_path = os.path.relpath(full_path).replace(os.sep, "/")
            try:
                with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()

                xml_chunk = f"""<document>
<source>{relative_path}</source>
{content}
</document>"""
                all_documents.append(xml_chunk)
                total_files += 1

            except Exception as e:
                print(f"Could not read file: {full_path}. Error: {e}")

    prefix = get_git_diff() if include_diff else ""
    project_content = (
        "Change as little lines of code as possible in order to implement the directive.\n"
        "If you are going to output files, only output files which you have changed as a complete raw code block\n"
        "Do not use xml tags. List the filepath above each changed file.\n"
        "Here is my current project:\n" + "\n".join(all_documents)
    )
    final_output = prefix + project_content

    if final_output.strip():
        pyperclip.copy(final_output)
        print(
            f"\n✅ Success! {'Diffs + ' if include_diff else ''}Formatted content "
            f"for {total_files} files has been copied to your clipboard."
        )
        if skipped_files:
            print(f"Skipped {skipped_files} files.")
    else:
        print("\nNo files were processed.")


if __name__ == "__main__":
    args = sys.argv[1:]
    include_diff_flag = "--include_diff" in args
    path_args = [a for a in args if a != "--include_diff"]
    folders_to_xml_clipboard(include_diff_flag, *path_args)
