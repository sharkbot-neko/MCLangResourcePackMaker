import os
import json
import shutil
import logging

from rich.console import Console
from rich.table import Table
from rich.markdown import Markdown

console = Console()

logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger("System")

def init():
    try:
        shutil.rmtree("output")
    except:
        pass

    os.makedirs("lang", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    os.system("cls")

    markdown = Markdown("""# MCLangResourcePackMaker
作成者: ねこDev

langフォルダに作成した言語jsonを配置してください。
___
""")
    console.print(markdown)

    table = Table(title="パックフォーマット")
    table.add_column("バージョン名", style="cyan")
    table.add_column("パックフォーマットID", style="magenta")

    table.add_row("1.21.1", "34")

    console.print(table)

    markdown = Markdown("""その他のパックフォーマットの概要は以下のWikiを参照してください↓

[日本語Wiki](https://ja.minecraft.wiki/w/パックフォーマット)
___
""")
    console.print(markdown)

def main():
    init()

    mod_id = input("ModIDを入力してください: ")

    try:
        pack_format = int(input("パックフォーマットを入力: "))
    except:
        logger.info("不正なパックフォーマットが入力されました..")
        return
    description = input("リソースパックの説明を入力: ")

    markdown = Markdown("""
___
""")
    console.print(markdown)

    logger.info("作成中..")

    with open("output/pack.mcmeta", mode="w") as pack_meta:
        json.dump({
            "pack": {
                "pack_format": pack_format,
                "description": description
            }
        }, pack_meta)
        logger.info("メタデータを設置しました。")

    assets_path = "output/assets/" + mod_id
    lang_path = assets_path + "/lang"

    os.makedirs(assets_path, exist_ok=True)

    shutil.copytree("lang", lang_path, dirs_exist_ok=True)

    logger.info("言語データを設置しました。")

    shutil.make_archive("output", "zip", root_dir="output")

    logger.info("output.zipを作成しました。")
    logger.info("処理が正常に完了しました。")

    os.system("pause")

main()