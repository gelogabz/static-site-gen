import os
import shutil
import sys

from blockmarkdown import extract_title, markdown_to_html_node


def copy_static(source: str, destination: str) -> None:
    if os.path.exists(destination):
        for entry in os.listdir(destination):
            path = os.path.join(destination, entry)
            if os.path.isfile(path):
                os.remove(path)
            else:
                shutil.rmtree(path)
    else:
        os.mkdir(destination)

    _copy_recursive(source, destination)


def _copy_recursive(source: str, destination: str) -> None:
    for entry in os.listdir(source):
        source_path = os.path.join(source, entry)
        destination_path = os.path.join(destination, entry)
        if os.path.isfile(source_path):
            shutil.copy(source_path, destination_path)
            print(f"Copied {source_path} -> {destination_path}")
        else:
            os.mkdir(destination_path)
            _copy_recursive(source_path, destination_path)


def generate_page(
    from_path: str, template_path: str, dest_path: str, basepath: str
) -> None:
    print(
        f"Generating page from {from_path} to {dest_path} using {template_path}"
    )

    with open(from_path, encoding="utf-8") as markdown_file:
        markdown = markdown_file.read()
    with open(template_path, encoding="utf-8") as template_file:
        template = template_file.read()

    content_html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)

    page_html = (
        template.replace("{{ Title }}", title)
        .replace("{{ Content }}", content_html)
        .replace('href="/', f'href="{basepath}')
        .replace('src="/', f'src="{basepath}')
    )

    destination_dir = os.path.dirname(dest_path)
    if destination_dir:
        os.makedirs(destination_dir, exist_ok=True)
    with open(dest_path, "w", encoding="utf-8") as destination_file:
        destination_file.write(page_html)


def generate_pages_recursive(
    dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str
) -> None:
    os.makedirs(dest_dir_path, exist_ok=True)
    for entry in os.listdir(dir_path_content):
        source_path = os.path.join(dir_path_content, entry)
        if os.path.isfile(source_path):
            if entry.endswith(".md"):
                dest_path = os.path.join(dest_dir_path, entry[:-3] + ".html")
                generate_page(source_path, template_path, dest_path, basepath)
        else:
            generate_pages_recursive(
                source_path,
                template_path,
                os.path.join(dest_dir_path, entry),
                basepath,
            )


def main() -> None:
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    copy_static("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)


if __name__ == "__main__":
    main()
