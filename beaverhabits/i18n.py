"""UI translations only; persisted names, status values and keys stay unchanged."""

import calendar
import datetime

from beaverhabits.configs import settings

ZH_CN = {
    "Beaver Habit Tracker": "Beaver 习惯追踪",
    "Habits": "习惯",
    "Demo": "演示",
    "Add": "添加",
    "Add habit": "添加习惯",
    "Tools": "工具",
    "Reorder": "排序与归档",
    "Export": "导出",
    "Import": "导入",
    "Stats": "统计",
    "Help": "帮助",
    "Logout": "退出登录",
    "Settings": "设置",
    "Edit": "编辑",
    "Duplicate": "复制",
    "Archive": "归档",
    "Edit habit": "编辑习惯",
    "Sort": "排序",
    "Date": "日期",
    "by Name": "按名称",
    "by Category": "按分类",
    "Manually": "手动排序",
    "List is empty.": "还没有习惯，请从右上角菜单添加。",
    "New item": "新习惯（输入后按回车添加）",
    "Name": "名称",
    "Name is required": "请输入习惯名称",
    "Too long": "内容过长",
    "Too long!": "内容过长！",
    "Yes": "是",
    "No": "否",
    "Save": "保存",
    "Saved": "已保存",
    "Reset": "重置",
    "Test": "测试",
    "Times": "次数",
    "Every": "每",
    "Day(s)": "天",
    "Week(s)": "周",
    "Month(s)": "月",
    "Year(s)": "年",
    "Completion Status": "完成状态",
    "Default Status": "默认状态",
    "Custom Status": "自定义状态",
    "Default status buttons shown in the note dialog (e.g. yes, no, skip).": "笔记窗口中的默认状态按钮。yes 和 no 会显示为中文，存储值保持不变。",
    "Map a status to tags that are auto-appended to the note on click.": "设置点击状态按钮后，自动追加到笔记的标签。",
    "e.g. yes, no, skip": "例如：yes、no、skip",
    "e.g. skip:#amber #skip": "例如：skip:#amber #skip",
    "Edit default completion status": "编辑默认完成状态",
    "Invalid period type": "周期类型无效",
    "Invalid interval": "请输入有效的次数和间隔",
    "Invalid period count": "周期和次数必须大于零",
    "Note": "笔记",
    "Note ({label})": "笔记（{label}）",
    "Notes": "笔记",
    "History": "历史记录",
    "Best Streaks": "最佳连续记录",
    "Press and hold to add notes/descriptions": "长按日期方格添加笔记或说明",
    "Last 3 Months": "最近三个月",
    "Last 6 Months": "最近六个月",
    "Last Year": "最近一年",
    "Custom Range": "自定义范围",
    "Date range": "日期范围",
    "Apply": "应用",
    "Close": "关闭",
    "Invalid date range. Use YYYY-MM-DD - YYYY-MM-DD": "日期范围无效，请使用 YYYY-MM-DD - YYYY-MM-DD 格式",
    "Today": "今天",
    "Yesterday": "昨天",
    "{days} days ago": "{days} 天前",
    "{count} years": "{count} 年",
    "{count} months": "{count} 个月",
    "{count} days": "{count} 天",
    "Are you sure to delete habit: {name}?": "确定删除习惯“{name}”吗？",
    "No habits to export": "没有可导出的习惯",
    "Export JSON": "导出 JSON",
    "Export to JSON for a nice way to share and re-import your habits anytime.": "导出 JSON 备份，之后可以通过“导入”恢复习惯和打卡记录。",
    "Restore your existing setup and continue": "上传 JSON 或 CSV 文件以恢复已有记录",
    "Import failed: Invalid JSON": "导入失败：JSON 格式无效",
    "No habits found": "文件中没有习惯记录",
    "Unsupported format": "不支持此文件格式",
    "Import {added} new habits and merge {merged} existing habits?": "确定新增 {added} 个习惯，并合并 {merged} 个已有习惯吗？",
    "Imported {count} habits": "已导入 {count} 个习惯",
    "Backup": "备份",
    "Delete": "删除",
    "Backup your habits to JSON daily at midnight.": "每天午夜将习惯备份为 JSON。",
    "Custom CSS": "自定义样式（CSS）",
    "API Token": "API 令牌",
    "Usage": "用法",
    "Copied to clipboard": "已复制到剪贴板",
    "Token has been reset": "令牌已重置",
    "Token deleted": "令牌已删除",
    "Token created": "令牌已创建",
    "Copy": "复制",
    "Create": "创建",
    "Email": "邮箱",
    "Password": "密码",
    "Confirm password": "确认密码",
    "New password": "新密码",
    "Sign in": "登录",
    "Sign up": "注册",
    "Reset password": "重置密码",
    "Forgot password?": "忘记密码？",
    "Continue": "继续",
    "Email is required": "请输入邮箱",
    "Password is required": "请输入密码",
    "Passwords do not match": "两次密码不一致",
    "email or password wrong!": "邮箱或密码错误",
    "Local offline mode": "本地离线模式",
    "Your habits are saved automatically on this computer. Export JSON for an extra backup.": "习惯会自动保存在这台电脑上。你也可以导出 JSON 文件，另存一份备份。",
    "Keep the local server running while using the app. External internet is not required.": "使用时请保持本地服务运行，无需连接外网。",
    "Open the menu to add habits. Click a date square to check in; press and hold to add a note.": "从右上角菜单添加习惯。点击日期方格打卡，长按可添加笔记。",
    "Go to home page": "返回首页",
    "Habit name": "习惯名称",
    "press enter to save": "按回车保存",
    "Star habit": "置顶习惯",
    "move to top of list": "移至列表顶部",
    "Delete habit": "删除或归档习惯",
    "menu": "菜单",
}


def t(message: str, **values) -> str:
    text = ZH_CN.get(message, message) if settings.LANGUAGE == "zh-CN" else message
    return text.format(**values) if values else text


def weekday_name(day: int) -> str:
    return (
        ("周一", "周二", "周三", "周四", "周五", "周六", "周日")[day]
        if settings.LANGUAGE == "zh-CN"
        else calendar.day_abbr[day]
    )


def month_name(month: int) -> str:
    return f"{month}月" if settings.LANGUAGE == "zh-CN" else calendar.month_abbr[month]


def date_label(day: datetime.date) -> str:
    return (
        f"{day.year}年{day.month}月{day.day}日"
        if settings.LANGUAGE == "zh-CN"
        else day.strftime("%B %d, %Y")
    )


def completion_label(value: str) -> str:
    if settings.LANGUAGE == "zh-CN":
        return {"yes": "完成", "no": "未完成", "skip": "跳过"}.get(value, value)
    return value
