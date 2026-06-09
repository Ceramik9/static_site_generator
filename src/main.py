from update_site import copy_static_files, generate_pages_recursively

def main():
    copy_static_files()
    generate_pages_recursively("content", "template.html", "public")

main()
