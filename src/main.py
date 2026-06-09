import sys
from update_site import copy_static_files, generate_pages_recursively




def main():
    args = sys.argv
    basepath = str(args[1])
    if not basepath:
        basepath = "/"
    copy_static_files()
    generate_pages_recursively("content", "template.html", "docs", basepath)

main()
