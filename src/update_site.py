"""Function to update all content of the static site"""

import os
import shutil
from block_functions import markdown_to_blocks
from pathlib import Path
from htmlnode import HTMLNode, markdown_to_html_node

def copy_static_files(static_dir="static", public_dir="public", nested=False):
    if not nested:
        if os.path.exists(public_dir):
            print("Old public directory deleted.")
            shutil.rmtree(public_dir)
    if not os.path.exists(public_dir):
        os.mkdir(public_dir)
        print(f"New {public_dir} directory created.")
        print("--------------------------------------------------")
    list_of_items = os.listdir(static_dir)
    print(f"Items found in {static_dir} directory:")
    for item in list_of_items:
        if os.path.isfile(os.path.join(static_dir, item)):
            print(f"- file - {item}")
        else:
            print(f"- directory - {item}")
    print("--------------------------------------------------")
    print("Actions:")
    for item in list_of_items:
        if os.path.isfile(os.path.join(static_dir, item)):
            shutil.copy(os.path.join(static_dir, item), public_dir)
            print(f"{os.path.join(static_dir, item)} | file copied to | {public_dir}")
        else:
            new_static_dir = os.path.join(static_dir, item)
            new_public_dir = os.path.join(public_dir, item)
            print("==================================================")
            copy_static_files(new_static_dir, new_public_dir, nested=True)
    return


def extract_title(markdown: str) -> str:
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        if block.startswith("# "):
            return block[2:]
    raise Exception("Error: Title not found")

def generate_page(from_path, template_path, dest_path, basepath="/"):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    md_path = Path(from_path)
    temp_path = Path(template_path)
    from_path_content = md_path.read_text()
    temp_path_content = temp_path.read_text()
    content = markdown_to_html_node(from_path_content).to_html()
    title = extract_title(from_path_content)
    update_title = temp_path_content.replace("{{ Title }}", title)
    update_content = update_title.replace("{{ Content }}", content)
    update_href = update_content.replace('href="/', f'href="{basepath}')
    update_src = update_href.replace('src="/', f'src="{basepath}')
    new_file_path = Path(dest_path)
    new_file_path.write_text(update_src)
    return

def generate_pages_recursively(dir_path_content, template_path, dest_dir_path, basepath="/"):
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)
        print(f"New {dest_dir_path} directory created.")
        print("--------------------------------------------------")
    dir_items = os.listdir(dir_path_content)
    for item in dir_items:
        current_item = os.path.join(dir_path_content, item)
        new_file = os.path.join(dest_dir_path, item.replace(".md", ".html"))
        if os.path.isfile(current_item):
            generate_page(current_item, template_path, new_file, basepath)
        else:
            new_content_dir = os.path.join(dir_path_content, item)
            new_dest_dir = os.path.join(dest_dir_path, item)
            print("==================================================")
            generate_pages_recursively(new_content_dir, template_path, new_dest_dir, basepath)
    return

