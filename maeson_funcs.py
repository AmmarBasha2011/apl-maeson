"""مولّد تلقائياً — مكتبة maeson لـ APL.

مكتبة maeson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية maeson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAESON_FUNCS = {
    "مايسون_جيستوري_ديتيكت_لير_نوع": "maeson.gistory.detect_layer_type",
    "مايسون_جيستوري_ستوري": "maeson.gistory.Story",
    "مايسون_جيستوري_ستوري_كونترولير": "maeson.gistory.StoryController",
    "مايسون_جيستوري_ستوري_كونترولير_ديسبلي": "maeson.gistory.StoryController.display",
    "مايسون_جيستوري_سين": "maeson.gistory.Scene",
    "مايسون_جيستوري_سين_بويلدير": "maeson.gistory.SceneBuilder",
    "مايسون_جيستوري_سين_بويلدير_ديسبلي": "maeson.gistory.SceneBuilder.display",
    "مايسون_فولماب_طبّق": "maeson.folmap.Map",
    "مايسون_فولماب_طبّق_أضف_باسيماب": "maeson.folmap.Map.add_basemap",
    "مايسون_فولماب_طبّق_أضف_جدف": "maeson.folmap.Map.add_gdf",
    "مايسون_فولماب_طبّق_أضف_جيوجسون": "maeson.folmap.Map.add_geojson",
    "مايسون_فولماب_طبّق_أضف_راستير": "maeson.folmap.Map.add_raster",
    "مايسون_فولماب_طبّق_أضف_شب": "maeson.folmap.Map.add_shp",
    "مايسون_فولماب_طبّق_أضف_فيكتور": "maeson.folmap.Map.add_vector",
    "مايسون_فولماب_طبّق_أضف_قسّم_طبّق": "maeson.folmap.Map.add_split_map",
    "مايسون_فولماب_طبّق_أضف_لير_كونترول": "maeson.folmap.Map.add_layer_control",
    "مايسون_كومون_هيلو_ورلد": "maeson.common.hello_world",
    "مايسون_مايسون_طبّق": "maeson.maeson.Map",
    "مايسون_مايسون_طبّق_أضف_باسيماب": "maeson.maeson.Map.add_basemap",
    "مايسون_مايسون_طبّق_أضف_باسيماب_دروبدون": "maeson.maeson.Map.add_basemap_dropdown",
    "مايسون_مايسون_طبّق_أضف_جيوجسون": "maeson.maeson.Map.add_geojson",
    "مايسون_مايسون_طبّق_أضف_راستير": "maeson.maeson.Map.add_raster",
    "مايسون_مايسون_طبّق_أضف_فيديو": "maeson.maeson.Map.add_video",
    "مايسون_مايسون_طبّق_أضف_فيكتور": "maeson.maeson.Map.add_vector",
    "مايسون_مايسون_طبّق_أضف_لير_كونترول": "maeson.maeson.Map.add_layer_control",
    "مايسون_مايسون_طبّق_أضف_ومس_لير": "maeson.maeson.Map.add_wms_layer",
    "مايسون_مايسون_طبّق_أضف_يرثينجين": "maeson.maeson.Map.add_earthengine",
    "مايسون_مايسون_طبّق_أضف_يماج": "maeson.maeson.Map.add_image",
    "مايسون_مايسون_طبّق_سينتير_وبجيكت": "maeson.maeson.Map.center_object",
    "مايسون_مايسون_طبّق_ضبط_سينتير": "maeson.maeson.Map.set_center",
    "مايسون_مايسون_طبّق_لير": "maeson.maeson.Map.layer",
}

MAESON_CONSTS = {
}

IMPORT_MODULES = ['maeson', 'maeson.common', 'maeson.folmap', 'maeson.gistory', 'maeson.maeson']
IMPORT_CHECK = r"(?<![\w.])(?:maeson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAESON_HELP = [
    "# maeson - مكتبة maeson للغة APL",
]

_MAESON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _maeson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAESON_CONSTS:
        return MAESON_CONSTS[word]
    if word in MAESON_FUNCS:
        return MAESON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAESON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAESON_TOKEN.sub(_maeson_replace, text)
