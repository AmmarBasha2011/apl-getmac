"""مولّد تلقائياً — مكتبة getmac لـ APL.

مكتبة getmac للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية getmac، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GETMAC_FUNCS = {
    "جيتماك_جيتماك_ارب_فارياوس_ارجس": "getmac.getmac.ArpVariousArgs",
    "جيتماك_جيتماك_ارب_فارياوس_ارجس_تيست": "getmac.getmac.ArpVariousArgs.test",
    "جيتماك_جيتماك_ارب_فارياوس_ارجس_جلب": "getmac.getmac.ArpVariousArgs.get",
    "جيتماك_جيتماك_ارب_فريبسد": "getmac.getmac.ArpFreebsd",
    "جيتماك_جيتماك_ارب_فريبسد_تيست": "getmac.getmac.ArpFreebsd.test",
    "جيتماك_جيتماك_ارب_فريبسد_جلب": "getmac.getmac.ArpFreebsd.get",
    "جيتماك_جيتماك_ارب_ملف": "getmac.getmac.ArpFile",
    "جيتماك_جيتماك_ارب_ملف_تيست": "getmac.getmac.ArpFile.test",
    "جيتماك_جيتماك_ارب_ملف_جلب": "getmac.getmac.ArpFile.get",
    "جيتماك_جيتماك_ارب_وبينبسد": "getmac.getmac.ArpOpenbsd",
    "جيتماك_جيتماك_ارب_وبينبسد_تيست": "getmac.getmac.ArpOpenbsd.test",
    "جيتماك_جيتماك_ارب_وبينبسد_جلب": "getmac.getmac.ArpOpenbsd.get",
    "جيتماك_جيتماك_ارب_يكس": "getmac.getmac.ArpExe",
    "جيتماك_جيتماك_ارب_يكس_تيست": "getmac.getmac.ArpExe.test",
    "جيتماك_جيتماك_ارب_يكس_جلب": "getmac.getmac.ArpExe.get",
    "جيتماك_جيتماك_اربينج_هوست": "getmac.getmac.ArpingHost",
    "جيتماك_جيتماك_اربينج_هوست_تيست": "getmac.getmac.ArpingHost.test",
    "جيتماك_جيتماك_اربينج_هوست_جلب": "getmac.getmac.ArpingHost.get",
    "جيتماك_جيتماك_افتراضي_يفاك_افتح_بسد": "getmac.getmac.DefaultIfaceOpenBsd",
    "جيتماك_جيتماك_افتراضي_يفاك_افتح_بسد_تيست": "getmac.getmac.DefaultIfaceOpenBsd.test",
    "جيتماك_جيتماك_افتراضي_يفاك_افتح_بسد_جلب": "getmac.getmac.DefaultIfaceOpenBsd.get",
    "جيتماك_جيتماك_افتراضي_يفاك_راوت_جلب_كوماند": "getmac.getmac.DefaultIfaceRouteGetCommand",
    "جيتماك_جيتماك_افتراضي_يفاك_راوت_جلب_كوماند_تيست": "getmac.getmac.DefaultIfaceRouteGetCommand.test",
    "جيتماك_جيتماك_افتراضي_يفاك_راوت_جلب_كوماند_جلب": "getmac.getmac.DefaultIfaceRouteGetCommand.get",
    "جيتماك_جيتماك_افتراضي_يفاك_راوت_كوماند": "getmac.getmac.DefaultIfaceRouteCommand",
    "جيتماك_جيتماك_افتراضي_يفاك_راوت_كوماند_تيست": "getmac.getmac.DefaultIfaceRouteCommand.test",
    "جيتماك_جيتماك_افتراضي_يفاك_راوت_كوماند_جلب": "getmac.getmac.DefaultIfaceRouteCommand.get",
    "جيتماك_جيتماك_افتراضي_يفاك_فري_بسد": "getmac.getmac.DefaultIfaceFreeBsd",
    "جيتماك_جيتماك_افتراضي_يفاك_فري_بسد_تيست": "getmac.getmac.DefaultIfaceFreeBsd.test",
    "جيتماك_جيتماك_افتراضي_يفاك_فري_بسد_جلب": "getmac.getmac.DefaultIfaceFreeBsd.get",
    "جيتماك_جيتماك_افتراضي_يفاك_لينوكس_راوت_ملف": "getmac.getmac.DefaultIfaceLinuxRouteFile",
    "جيتماك_جيتماك_افتراضي_يفاك_لينوكس_راوت_ملف_تيست": "getmac.getmac.DefaultIfaceLinuxRouteFile.test",
    "جيتماك_جيتماك_افتراضي_يفاك_لينوكس_راوت_ملف_جلب": "getmac.getmac.DefaultIfaceLinuxRouteFile.get",
    "جيتماك_جيتماك_افتراضي_يفاك_يب_راوت": "getmac.getmac.DefaultIfaceIpRoute",
    "جيتماك_جيتماك_افتراضي_يفاك_يب_راوت_تيست": "getmac.getmac.DefaultIfaceIpRoute.test",
    "جيتماك_جيتماك_افتراضي_يفاك_يب_راوت_جلب": "getmac.getmac.DefaultIfaceIpRoute.get",
    "جيتماك_جيتماك_تشيك_كوماند": "getmac.getmac.check_command",
    "جيتماك_جيتماك_تشيك_مسار": "getmac.getmac.check_path",
    "جيتماك_جيتماك_جلب_حسب_ميثود": "getmac.getmac.get_by_method",
    "جيتماك_جيتماك_جلب_ماك_ادريس": "getmac.getmac.get_mac_address",
    "جيتماك_جيتماك_جلب_ميثود_حسب_اسم": "getmac.getmac.get_method_by_name",
    "جيتماك_جيتماك_جلب_ينستانك_فروم_ذاكرة_مؤقتة": "getmac.getmac.get_instance_from_cache",
    "جيتماك_جيتماك_جيتماك_يكس": "getmac.getmac.GetmacExe",
    "جيتماك_جيتماك_جيتماك_يكس_تيست": "getmac.getmac.GetmacExe.test",
    "جيتماك_جيتماك_جيتماك_يكس_جلب": "getmac.getmac.GetmacExe.get",
    "جيتماك_جيتماك_داروين_نيتوركسيتوب_يفاك": "getmac.getmac.DarwinNetworksetupIface",
    "جيتماك_جيتماك_داروين_نيتوركسيتوب_يفاك_تيست": "getmac.getmac.DarwinNetworksetupIface.test",
    "جيتماك_جيتماك_داروين_نيتوركسيتوب_يفاك_جلب": "getmac.getmac.DarwinNetworksetupIface.get",
    "جيتماك_جيتماك_سيس_يفاك_ملف": "getmac.getmac.SysIfaceFile",
    "جيتماك_جيتماك_سيس_يفاك_ملف_تيست": "getmac.getmac.SysIfaceFile.test",
    "جيتماك_جيتماك_سيس_يفاك_ملف_جلب": "getmac.getmac.SysIfaceFile.get",
    "جيتماك_جيتماك_فكنتل_يفاك": "getmac.getmac.FcntlIface",
    "جيتماك_جيتماك_فكنتل_يفاك_تيست": "getmac.getmac.FcntlIface.test",
    "جيتماك_جيتماك_فكنتل_يفاك_جلب": "getmac.getmac.FcntlIface.get",
    "جيتماك_جيتماك_كتيبيس_هوست": "getmac.getmac.CtypesHost",
    "جيتماك_جيتماك_كتيبيس_هوست_تيست": "getmac.getmac.CtypesHost.test",
    "جيتماك_جيتماك_كتيبيس_هوست_جلب": "getmac.getmac.CtypesHost.get",
    "جيتماك_جيتماك_ميثود": "getmac.getmac.Method",
    "جيتماك_جيتماك_ميثود_تيست": "getmac.getmac.Method.test",
    "جيتماك_جيتماك_ميثود_جلب": "getmac.getmac.Method.get",
    "جيتماك_جيتماك_نيتستات_يفاك": "getmac.getmac.NetstatIface",
    "جيتماك_جيتماك_نيتستات_يفاك_تيست": "getmac.getmac.NetstatIface.test",
    "جيتماك_جيتماك_نيتستات_يفاك_جلب": "getmac.getmac.NetstatIface.get",
    "جيتماك_جيتماك_وميك_يكس": "getmac.getmac.WmicExe",
    "جيتماك_جيتماك_وميك_يكس_تيست": "getmac.getmac.WmicExe.test",
    "جيتماك_جيتماك_وميك_يكس_جلب": "getmac.getmac.WmicExe.get",
    "جيتماك_جيتماك_ويد_ارب_جلب_نود": "getmac.getmac.UuidArpGetNode",
    "جيتماك_جيتماك_ويد_ارب_جلب_نود_تيست": "getmac.getmac.UuidArpGetNode.test",
    "جيتماك_جيتماك_ويد_ارب_جلب_نود_جلب": "getmac.getmac.UuidArpGetNode.get",
    "جيتماك_جيتماك_ويد_لانسكان": "getmac.getmac.UuidLanscan",
    "جيتماك_جيتماك_ويد_لانسكان_تيست": "getmac.getmac.UuidLanscan.test",
    "جيتماك_جيتماك_ويد_لانسكان_جلب": "getmac.getmac.UuidLanscan.get",
    "جيتماك_جيتماك_يب_لينك_يفاك": "getmac.getmac.IpLinkIface",
    "جيتماك_جيتماك_يب_لينك_يفاك_تيست": "getmac.getmac.IpLinkIface.test",
    "جيتماك_جيتماك_يب_لينك_يفاك_جلب": "getmac.getmac.IpLinkIface.get",
    "جيتماك_جيتماك_يب_نيغبور_شو": "getmac.getmac.IpNeighborShow",
    "جيتماك_جيتماك_يب_نيغبور_شو_تيست": "getmac.getmac.IpNeighborShow.test",
    "جيتماك_جيتماك_يب_نيغبور_شو_جلب": "getmac.getmac.IpNeighborShow.get",
    "جيتماك_جيتماك_يبكونفيج_يكس": "getmac.getmac.IpconfigExe",
    "جيتماك_جيتماك_يبكونفيج_يكس_تيست": "getmac.getmac.IpconfigExe.test",
    "جيتماك_جيتماك_يبكونفيج_يكس_جلب": "getmac.getmac.IpconfigExe.get",
    "جيتماك_جيتماك_يفكونفيج_وثير": "getmac.getmac.IfconfigOther",
    "جيتماك_جيتماك_يفكونفيج_وثير_تيست": "getmac.getmac.IfconfigOther.test",
    "جيتماك_جيتماك_يفكونفيج_وثير_جلب": "getmac.getmac.IfconfigOther.get",
    "جيتماك_جيتماك_يفكونفيج_ويث_يفاك_ارج": "getmac.getmac.IfconfigWithIfaceArg",
    "جيتماك_جيتماك_يفكونفيج_ويث_يفاك_ارج_تيست": "getmac.getmac.IfconfigWithIfaceArg.test",
    "جيتماك_جيتماك_يفكونفيج_ويث_يفاك_ارج_جلب": "getmac.getmac.IfconfigWithIfaceArg.get",
    "جيتماك_جيتماك_يفكونفيج_يثير": "getmac.getmac.IfconfigEther",
    "جيتماك_جيتماك_يفكونفيج_يثير_تيست": "getmac.getmac.IfconfigEther.test",
    "جيتماك_جيتماك_يفكونفيج_يثير_جلب": "getmac.getmac.IfconfigEther.get",
    "جيتماك_جيتماك_ينيتياليز_ميثود_ذاكرة_مؤقتة": "getmac.getmac.initialize_method_cache",
    "جيتماك_شوتيلوهيتش_وهيتش": "getmac.shutilwhich.which",
}

GETMAC_CONSTS = {
    "جيتماك_جيتماك_BSD": "getmac.getmac.BSD",
    "جيتماك_جيتماك_DEBUG": "getmac.getmac.DEBUG",
    "جيتماك_جيتماك_FORCE_ميثود": "getmac.getmac.FORCE_METHOD",
    "جيتماك_جيتماك_IP4": "getmac.getmac.IP4",
    "جيتماك_جيتماك_IP6": "getmac.getmac.IP6",
    "جيتماك_جيتماك_LINUX": "getmac.getmac.LINUX",
    "جيتماك_جيتماك_MAC_RE_COLON": "getmac.getmac.MAC_RE_COLON",
    "جيتماك_جيتماك_MAC_RE_DASH": "getmac.getmac.MAC_RE_DASH",
    "جيتماك_جيتماك_MAC_RE_SHORT": "getmac.getmac.MAC_RE_SHORT",
    "جيتماك_جيتماك_PATH_STR": "getmac.getmac.PATH_STR",
    "جيتماك_جيتماك_PORT": "getmac.getmac.PORT",
    "جيتماك_جيتماك_PY2": "getmac.getmac.PY2",
    "جيتماك_جيتماك_TYPE_تشيكينج": "getmac.getmac.TYPE_CHECKING",
    "جيتماك_جيتماك_WSL": "getmac.getmac.WSL",
    "جيتماك_جيتماك_افتراضي_IFACE": "getmac.getmac.DEFAULT_IFACE",
    "جيتماك_جيتماك_اندرويد": "getmac.getmac.ANDROID",
    "جيتماك_جيتماك_بلاتفورم": "getmac.getmac.PLATFORM",
    "جيتماك_جيتماك_داروين": "getmac.getmac.DARWIN",
    "جيتماك_جيتماك_ديفنول": "getmac.getmac.DEVNULL",
    "جيتماك_جيتماك_سولاريس": "getmac.getmac.SOLARIS",
    "جيتماك_جيتماك_فريبسد": "getmac.getmac.FREEBSD",
    "جيتماك_جيتماك_نوافذ": "getmac.getmac.WINDOWS",
    "جيتماك_جيتماك_نيتبسد": "getmac.getmac.NETBSD",
    "جيتماك_جيتماك_هوستنام": "getmac.getmac.HOSTNAME",
    "جيتماك_جيتماك_وارنيد_ونسوبورتيد_بيثونس": "getmac.getmac.WARNED_UNSUPPORTED_PYTHONS",
    "جيتماك_جيتماك_وبينبسد": "getmac.getmac.OPENBSD",
    "جيتماك_جيتماك_وفيريد_بلاتفورم": "getmac.getmac.OVERRIDE_PLATFORM",
    "جيتماك_جيتماك_يفكونفيج_REGEX": "getmac.getmac.IFCONFIG_REGEX",
    "جيتماك_جيتماك_ينتيرفاك": "getmac.getmac.INTERFACE",
}

IMPORT_MODULES = ['getmac', 'getmac.getmac', 'getmac.shutilwhich']
IMPORT_CHECK = r"(?<![\w.])(?:getmac)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GETMAC_HELP = [
    "# getmac - مكتبة getmac للغة APL",
]

_GETMAC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _getmac_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GETMAC_CONSTS:
        return GETMAC_CONSTS[word]
    if word in GETMAC_FUNCS:
        return GETMAC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GETMAC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GETMAC_TOKEN.sub(_getmac_replace, text)
