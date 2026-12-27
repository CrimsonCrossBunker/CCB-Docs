#!/usr/bin/env python3
"""Generate bilingual Lua Platform v1 API Dictionary volumes and Hooks Reference.

The CCB source repository remains authoritative.  This generator reads
``data/lua/reference/ccb_platform_api_v1.json``,
``data/lua/types/ccb_platform_v1.d.lua``, ``data/lua/types/ccb_hooks.d.lua``,
and supporting hook/std sources from the pinned commit (or ``--commit``
override) via ``git show`` and writes 13 domain-partitioned bilingual Markdown
volumes under ``docs/{zh_CN,en}/api/lua/v1/reference/`` plus the auto-generated
``docs/{zh_CN,en}/api/lua/v1/hooks-reference.md``.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import jsonschema
import yaml


ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config/lua-platform-v1-reference.yml"
GLOSSARY_PATH = ROOT / "config/lua-api-zh-glossary.yml"
SNIPPETS_PATH = ROOT / "config/lua-api-snippets.yml"
LANGUAGES = ("zh_CN", "en")
SOURCE_BASE_URL = (
    "https://github.com/CrimsonCrossBunker/"
    "Cataclysm-Cleanwater-Bomb/blob"
)

SINGLETON_DISPLAY_PREFIX: dict[str, str] = {
    "CcbPlatformContent": "ccb.content",
    "CcbPlatformRuntime": "ccb.runtime",
    "CcbPlatformServices": "ccb.services",
    "CcbPlatformDialogueApi": "ccb.dialogue",
    "CcbPlatformTasks": "ccb.tasks",
    "CcbPlatformPresentation": "ccb.presentation",
    "CcbHandlesApi": "ccb.services.handles",
    "CcbPlatformNativeEventsApi": "ccb.services.native_events",
}

ENGLISH_TERM_ZH: dict[str, str] = {
    "abs": "绝对",
    "absolute": "绝对",
    "access": "访问",
    "achievement": "成就",
    "achievements": "成就",
    "action": "动作",
    "actions": "动作",
    "activate": "激活",
    "activated": "激活",
    "activation": "激活",
    "active": "启用",
    "activities": "活动",
    "activity": "活动",
    "actor": "角色",
    "actors": "角色",
    "add": "添加",
    "addiction": "成瘾",
    "addictions": "成瘾",
    "adjust": "调整",
    "adjustment": "调整",
    "adjustments": "调整",
    "advance": "推进",
    "after": "之后",
    "age": "年龄",
    "aid": "辅助工具",
    "aim": "瞄准",
    "ai": "AI",
    "airtight": "气密",
    "alert": "警戒",
    "allow": "允许",
    "allowed": "允许",
    "ally": "盟友",
    "alt": "备选",
    "altitude": "高度",
    "ammo": "弹药",
    "ammunition": "弹药",
    "amount": "数量",
    "anatomy": "身体结构",
    "angle": "角度",
    "anger": "愤怒",
    "append": "追加",
    "application": "应用",
    "apply": "应用",
    "area": "区域",
    "areas": "区域",
    "arg": "参数",
    "args": "参数",
    "argument": "参数",
    "arguments": "参数",
    "armor": "护甲",
    "array": "数组",
    "art": "艺术",
    "arts": "流派",
    "artifact": "神器",
    "adjacent": "相邻",
    "accepted": "接受的",
    "abstract": "抽象基类",
    "armed": "已上膛",
    "at": "位置",
    "all": "全部",
    "any": "任意",
    "ascii": "字符画",
    "assign": "分配",
    "assigned": "已分配",
    "attack": "攻击",
    "attacker": "攻击者",
    "attacks": "攻击",
    "attitude": "态度",
    "attribute": "属性",
    "attributes": "属性",
    "auto": "自动",
    "autolearn": "自动学会",
    "available": "可用",
    "avatar": "主角",
    "avoids": "避开",
    "axis": "坐标轴",
    "azimuth": "方位角",
    "base": "基础",
    "bash": "钝击",
    "batch": "批量",
    "battery": "电池",
    "before": "之前",
    "begin": "开始",
    "behavior": "行为",
    "biome": "生物群系",
    "bionic": "仿生插件",
    "bionics": "仿生插件",
    "blacklist": "黑名单",
    "block": "格挡",
    "blocked": "被格挡",
    "blueprint": "蓝图",
    "blueprints": "蓝图",
    "body": "身体",
    "bodypart": "身体部位",
    "bonus": "加成",
    "bonuses": "加成",
    "buffs": "增益效果",
    "buyer": "买方",
    "book": "书籍",
    "bool": "布尔值",
    "boost": "增强",
    "bounds": "边界",
    "box": "矩形区域",
    "breathability": "透气度",
    "bubble": "现实气泡",
    "buff": "增益",
    "build": "构建",
    "building": "建筑",
    "bullet": "子弹",
    "butchery": "屠宰",
    "button": "按钮",
    "by": "按",
    "byproduct": "副产物",
    "byproducts": "副产物",
    "cache": "缓存",
    "calendar": "日历",
    "call": "调用",
    "callback": "回调",
    "calories": "热量",
    "camp": "营地",
    "camps": "营地",
    "can": "是否能",
    "cancel": "取消",
    "candidate": "候选",
    "candidates": "候选",
    "canonical": "标准",
    "capacities": "容量",
    "capacity": "容量",
    "carried": "携带的",
    "cast": "施放",
    "categories": "分类",
    "category": "分类",
    "center": "中心",
    "chance": "概率",
    "change": "变更",
    "changed": "变更",
    "changes": "变更内容",
    "character": "角色",
    "characters": "角色",
    "charge": "充能",
    "charges": "充能次数",
    "check": "检查",
    "choice": "选项",
    "choices": "选项",
    "choose": "选择",
    "city": "城市",
    "class": "类别",
    "clear": "清除",
    "climate": "气候",
    "climbing": "攀爬",
    "clone": "克隆",
    "close": "关闭",
    "clothing": "衣物",
    "code": "代码",
    "color": "颜色",
    "combat": "战斗",
    "combine": "合并",
    "comestible": "食品",
    "command": "命令",
    "comment": "备注",
    "commit": "提交",
    "compare": "比较",
    "complete": "完成",
    "component": "材料",
    "components": "材料",
    "computer": "电脑",
    "condition": "条件",
    "conditional": "条件",
    "conditions": "条件",
    "conduct": "行为准则",
    "config": "配置",
    "confirm": "确认",
    "connect": "连接",
    "constants": "常量",
    "construction": "建造",
    "consume": "消耗",
    "contact": "接触",
    "container": "容器",
    "contains": "包含",
    "content": "内容",
    "contents": "内容",
    "context": "上下文",
    "control": "控制",
    "conversation": "对话",
    "cooldown": "冷却",
    "coord": "坐标",
    "coords": "坐标",
    "copy": "复制",
    "cost": "消耗",
    "count": "数量",
    "coverage": "覆盖率",
    "covers": "覆盖部位",
    "craft": "制作",
    "crafting": "制作",
    "create": "创建",
    "creature": "生物",
    "creatures": "生物",
    "current": "当前",
    "cursor": "游标",
    "custom": "自定义",
    "cut": "切割",
    "damage": "伤害",
    "dangerous": "危险",
    "data": "数据",
    "dawn": "黎明",
    "day": "白天",
    "days": "天数",
    "deact": "停用",
    "deactivate": "停用",
    "deadline": "截止时间",
    "dealer": "商人",
    "death": "死亡",
    "debug": "调试",
    "default": "默认",
    "defaults": "默认",
    "deg": "角度",
    "degradation": "衰减",
    "denominator": "分母",
    "dexterity": "敏捷",
    "dispersion": "散布",
    "distribution": "分布",
    "divable": "可潜水",
    "drops": "掉落",
    "efficiency": "效率",
    "engine": "引擎",
    "exercise": "锻炼",
    "existing": "已有",
    "experience": "经验",
    "extras": "额外内容",
    "failure": "失败",
    "follow": "跟随",
    "forbidden": "禁止的",
    "furn": "家具",
    "gameplay": "玩法查询",
    "gender": "性别",
    "glyphs": "字形",
    "graph": "图谱",
    "goal": "目标",
    "hallucinations": "幻觉",
    "healthy": "健康",
    "hit": "命中",
    "hostile": "敌对",
    "include": "包含",
    "intelligence": "智力",
    "into": "转为",
    "invert": "反转",
    "kcal": "千卡",
    "knockback": "击退",
    "lifespan": "寿命",
    "like": "类似",
    "locations": "地点",
    "looks": "外观",
    "male": "男性",
    "mana": "法力",
    "manager": "负责人",
    "match": "匹配",
    "models": "模型",
    "numerator": "分子",
    "obsolete": "已弃用",
    "operation": "操作",
    "outside": "室外",
    "overmaps": "大地图",
    "peak": "峰值",
    "penalty": "惩罚",
    "percent": "百分比",
    "perception": "感知",
    "permanent": "永久",
    "placements": "放置位置",
    "population": "种群数量",
    "practical": "实战",
    "pressure": "压力",
    "probability": "概率",
    "qualities": "工具品质",
    "rate": "倍率",
    "rating": "评分",
    "relationship": "关系",
    "relocation": "传送与迁移",
    "removed": "已移除",
    "rename": "重命名",
    "repair": "修理",
    "repetitions": "重复次数",
    "resource": "资源",
    "resources": "资源",
    "role": "角色职责",
    "rotation": "旋转角度",
    "rpm": "转速",
    "scaling": "缩放系数",
    "scent": "气味",
    "school": "学派",
    "seller": "卖方",
    "shore": "岸边",
    "sleepiness": "困倦度",
    "spread": "扩散",
    "stable": "稳定",
    "strategy": "策略",
    "strict": "严格模式",
    "student": "学员",
    "targeting": "选点与瞄准",
    "targets": "目标",
    "teachable": "可传授",
    "template": "模板",
    "ter": "地形",
    "terrains": "地形",
    "tire": "轮胎",
    "training": "训练",
    "unique": "唯一",
    "variant": "变体",
    "variants": "变体",
    "visibility": "可见度",
    "vision": "视野",
    "wall": "墙体",
    "weakpoint": "弱点",
    "where": "条件",
    "worker": "成员",
    "x": "横坐标 X",
    "y": "纵坐标 Y",
    "z": "楼层 Z",
    "chat": "闲聊",
    "comfort": "舒适度",
    "connection": "连接",
    "connections": "连接",
    "caller": "调用方",
    "chain": "连锁",
    "currency": "货币",
    "defense": "防御",
    "define": "定义",
    "definition": "定义",
    "definitions": "定义",
    "delay": "延迟",
    "delete": "删除",
    "delta": "变化量",
    "deltas": "变化量",
    "depth": "深度",
    "description": "说明",
    "descriptor": "描述表",
    "dest": "目标",
    "destination": "目标位置",
    "detach": "分离",
    "diagnostic": "诊断",
    "dialogue": "对话",
    "die": "死亡",
    "difficulty": "难度",
    "dimension": "维度",
    "dir": "方向",
    "direction": "方向",
    "disable": "禁用",
    "disabled": "已禁用",
    "disassembly": "拆解",
    "discount": "折扣",
    "disease": "疾病",
    "display": "显示",
    "disposition": "倾向",
    "distance": "距离",
    "divide": "相除",
    "dodge": "闪避",
    "drop": "丢弃",
    "due": "到期",
    "duration": "时长",
    "dusk": "黄昏",
    "dynamic": "动态",
    "edit": "修改",
    "effect": "状态效果",
    "effects": "状态效果",
    "elapsed": "已过",
    "elevator": "电梯",
    "elevation": "仰角",
    "emit": "释放",
    "emission": "释放物",
    "empty": "空",
    "enable": "启用",
    "enabled": "已启用",
    "enchantment": "附魔",
    "encode": "编码",
    "encumbrance": "累赘度",
    "end": "结束",
    "enemy": "敌人",
    "energy": "能量",
    "ensure": "确保",
    "entity": "实体",
    "entries": "条目",
    "entry": "条目",
    "enum": "枚举",
    "enums": "枚举",
    "environment": "环境",
    "environmental": "环境",
    "ephemeris": "星历",
    "equip": "装备",
    "equipment": "装备",
    "erase": "清除",
    "error": "错误",
    "euclidean": "欧氏",
    "evaluate": "求值",
    "event": "事件",
    "events": "事件",
    "every": "周期执行",
    "exact": "精确",
    "examine": "查看",
    "exists": "是否存在",
    "exp": "经验值",
    "expand": "展开",
    "expansion": "扩建",
    "explosion": "爆炸",
    "extend": "扩展",
    "extra": "额外",
    "faction": "派系",
    "factions": "派系",
    "factor": "系数",
    "fail": "失败",
    "fallback": "默认值",
    "fatigue": "疲劳",
    "fault": "故障",
    "faults": "故障",
    "fear": "恐惧",
    "field": "场",
    "fields": "场",
    "file": "文件",
    "filter": "筛选",
    "find": "查找",
    "finish": "完成",
    "fire": "火焰",
    "first": "首个",
    "flag": "标记",
    "flags": "标记",
    "focus": "专注",
    "follower": "随从",
    "followers": "随从",
    "food": "食物",
    "for": "对应",
    "force": "强制",
    "forecast": "预报",
    "forest": "森林",
    "forget": "遗忘",
    "format": "格式化",
    "frequency": "频率",
    "friendly": "友好",
    "from": "起始",
    "fuel": "燃料",
    "fun": "愉悦度",
    "furniture": "家具",
    "game": "游戏",
    "gendered": "性别化",
    "generate": "生成",
    "generation": "世代",
    "generator": "生成器",
    "get": "读取",
    "give": "给予",
    "global": "全局",
    "grading": "分级",
    "grant": "授予",
    "grapple": "擒抱",
    "grid": "网格",
    "group": "分组",
    "groups": "分组",
    "gun": "枪械",
    "gunmod": "枪械配件",
    "hallucination": "幻觉",
    "handle": "临时句柄",
    "handled": "已处理",
    "handler": "回调",
    "handles": "句柄",
    "harvest": "收获",
    "has": "是否拥有",
    "heal": "治疗",
    "healing": "治疗",
    "health": "健康",
    "height": "高度",
    "highway": "公路",
    "holder": "持有者",
    "holster": "枪套",
    "hook": "钩子",
    "hooks": "钩子",
    "horde": "尸潮",
    "hordes": "尸潮",
    "hour": "小时",
    "hp": "生命值",
    "humidity": "湿度",
    "hunger": "饥饿",
    "id": "ID",
    "identifier": "标识符",
    "ids": "ID 列表",
    "if": "如果",
    "in": "内",
    "index": "索引",
    "info": "信息",
    "initial": "初始",
    "input": "输入",
    "install": "安装",
    "insulation": "隔热",
    "integral": "整数",
    "intensity": "强度",
    "interaction": "交互",
    "interlocutor": "对话 NPC",
    "interval": "间隔",
    "inventory": "背包",
    "is": "是否",
    "item": "物品",
    "items": "物品",
    "key": "键",
    "keys": "键列表",
    "kill": "击杀",
    "killer": "击杀者",
    "kind": "类型",
    "kinds": "类型列表",
    "known": "已知",
    "label": "标签",
    "lake": "湖泊",
    "large": "大号",
    "last": "最后",
    "layout": "布局",
    "learn": "学习",
    "legacy": "旧版",
    "length": "长度",
    "level": "等级",
    "levels": "等级",
    "light": "光照",
    "lightning": "闪电",
    "limit": "上限",
    "limits": "上限",
    "line": "连线",
    "list": "列表",
    "load": "加载",
    "loaded": "已加载",
    "local": "局部",
    "location": "位置",
    "lock": "锁定",
    "log": "日志",
    "lore": "背景故事",
    "loss": "损失",
    "lunar": "月球",
    "magazine": "弹匣",
    "magic": "魔法",
    "manhattan": "曼哈顿",
    "map": "地图",
    "mapgen": "地图生成",
    "mark": "标记",
    "martial": "武术",
    "mask": "遮罩",
    "mass": "重量",
    "matched": "匹配",
    "material": "材质",
    "materials": "材质",
    "max": "最大",
    "maximum": "最大",
    "melee": "近战",
    "member": "成员",
    "members": "成员",
    "memorial": "纪念记录",
    "memory": "存储空间",
    "menu": "菜单",
    "merge": "合并",
    "message": "消息",
    "messages": "消息",
    "method": "方法",
    "migrate": "迁移",
    "migration": "迁移",
    "milligrams": "毫克",
    "millijoules": "毫焦",
    "min": "最小",
    "minimum": "最小",
    "minute": "分钟",
    "mirror": "镜像",
    "mission": "任务",
    "missions": "任务",
    "ml": "毫升",
    "mm": "毫米",
    "mod": "Mod",
    "mode": "模式",
    "modes": "模式",
    "modifier": "修正值",
    "modify": "修改",
    "mods": "Mod",
    "mon": "怪物",
    "monster": "怪物",
    "monsters": "怪物",
    "mood": "心情",
    "moon": "月相",
    "morale": "士气",
    "mount": "坐骑",
    "mounted": "骑乘中",
    "mouse": "鼠标",
    "move": "移动",
    "movement": "移动",
    "moves": "耗时",
    "msg": "消息",
    "multiplier": "倍率",
    "music": "音乐",
    "mutation": "突变",
    "mutations": "突变",
    "name": "名称",
    "native": "原生",
    "nearby": "附近",
    "need": "需求",
    "needs": "生理需求",
    "negate": "取反",
    "new": "新",
    "next": "下一个",
    "night": "夜晚",
    "note": "备注",
    "notice": "提醒",
    "notify": "通知",
    "now": "当前",
    "npc": "NPC",
    "npcs": "NPC",
    "null": "空值",
    "num": "数值",
    "number": "数值",
    "observe": "观测",
    "observer": "观察者",
    "ocean": "海洋",
    "of": "的",
    "offer": "提供",
    "offset": "偏移",
    "offsets": "偏移",
    "ok": "成功标志",
    "old": "旧",
    "on": "在",
    "only": "仅",
    "open": "打开",
    "opinion": "好感",
    "option": "选项",
    "optional": "可选",
    "options": "选项",
    "order": "顺序",
    "ordered": "有序",
    "ordinal": "序号",
    "origin": "原点",
    "output": "输出",
    "over": "超过",
    "overdue": "逾期",
    "overflow": "溢出",
    "overmap": "大地图",
    "override": "覆盖",
    "overrides": "覆盖",
    "owner": "所属方",
    "pack": "包",
    "page": "分页",
    "pain": "疼痛",
    "palette": "调色板",
    "param": "参数",
    "params": "参数",
    "part": "部件",
    "participant": "参与者",
    "participants": "参与者",
    "parts": "部件",
    "pass": "过境",
    "patch": "补丁",
    "path": "路径",
    "payload": "附加数据",
    "pending": "待定",
    "pet": "宠物",
    "phase": "阶段",
    "pickup": "拾取",
    "place": "地点",
    "plan": "规划",
    "platform": "平台",
    "play": "播放",
    "player": "玩家",
    "pocket": "口袋",
    "point": "点",
    "points": "点列表",
    "policy": "策略",
    "portion": "部位防护",
    "pos": "位置",
    "position": "坐标",
    "post": "后置",
    "postprocess": "后处理",
    "power": "威力",
    "practice": "练习",
    "pre": "前置",
    "precheck": "前置检查",
    "predicate": "条件",
    "predicates": "条件",
    "prefix": "前缀",
    "pressed": "刚按下",
    "prev": "上一个",
    "previous": "上一个",
    "price": "价格",
    "priority": "优先级",
    "processed": "结算",
    "profession": "职业",
    "proficiencies": "专长",
    "proficiency": "专长",
    "profile": "配置档案",
    "progress": "进度",
    "progression": "进度",
    "project": "投影",
    "prompt": "提示语",
    "propagate": "传播",
    "provider": "提供方",
    "purchase": "购买",
    "quality": "工具品质",
    "quantity": "数量",
    "query": "查询",
    "quote": "询价",
    "radiation": "辐射",
    "radio": "无线电",
    "radius": "半径",
    "ramp": "斜坡",
    "random": "随机",
    "range": "范围",
    "ratio": "比例",
    "read": "读取",
    "ready": "就绪",
    "real": "小数",
    "reason": "原因",
    "recenter": "重设中心",
    "recipe": "配方",
    "recipes": "配方",
    "record": "记录",
    "recoverable": "可回收",
    "rect": "矩形",
    "recurring": "周期性",
    "refresh": "刷新",
    "region": "区域",
    "register": "注册",
    "registry": "注册表",
    "reload": "重载",
    "remain": "余数",
    "remaining": "剩余",
    "remove": "移除",
    "replace": "替换",
    "replies": "回复",
    "reply": "回复",
    "request": "请求",
    "requested": "请求的",
    "require": "要求",
    "required": "必填",
    "requirement": "材料需求",
    "requirements": "材料需求",
    "requires": "需要",
    "reschedule": "重排",
    "reset": "重置",
    "resistance": "抗性",
    "response": "回复",
    "responses": "回复",
    "result": "结果",
    "results": "结果",
    "returned": "已返回",
    "reverse": "反转",
    "reversible": "可拆解",
    "revision": "版本号",
    "riding": "骑乘",
    "rigid": "硬壳定型",
    "roll": "掷骰",
    "root": "根",
    "round": "取整",
    "rule": "规则",
    "rules": "规则",
    "run": "运行",
    "runtime": "运行时",
    "safe": "安全",
    "safety": "安全",
    "sample": "抽样",
    "save": "保存",
    "scale": "比例尺",
    "scales": "比例",
    "scenario": "开局场景",
    "schedule": "预约",
    "scope": "作用域",
    "score": "得分",
    "sealed": "密封",
    "search": "搜索",
    "season": "季节",
    "second": "秒",
    "see": "看见",
    "seed": "种子",
    "seeing": "视野内",
    "selected": "选中的",
    "selector": "选择器",
    "send": "发送",
    "serde": "序列化",
    "set": "设置",
    "setting": "设置",
    "settings": "设置",
    "setup": "初始化",
    "severity": "严重级别",
    "shape": "形状",
    "shoot": "射击",
    "shop": "商店",
    "shopkeeper": "店主",
    "shots": "发数",
    "sight": "视线",
    "single": "单一",
    "site": "观测站",
    "size": "大小",
    "skill": "技能",
    "skills": "技能",
    "sleep": "睡眠",
    "slot": "槽位",
    "snapshot": "快照",
    "snippet": "文本片段",
    "snippets": "文本片段",
    "sound": "音效",
    "source": "来源",
    "space": "空间",
    "spawn": "生成",
    "spawns": "刷怪",
    "speaker": "说话方",
    "special": "特殊",
    "species": "物种",
    "speed": "速度",
    "spell": "法术",
    "spells": "法术",
    "spoil": "腐烂",
    "sprite": "贴图",
    "square": "方格",
    "stab": "穿刺",
    "stamina": "耐力",
    "start": "开始",
    "stat": "属性",
    "state": "状态",
    "static": "静态",
    "statistics": "统计",
    "stats": "属性",
    "status": "状态",
    "step": "步骤",
    "storage": "存储",
    "stow": "收起",
    "str": "字符串",
    "strength": "强度",
    "string": "字符串",
    "sub": "子",
    "subcategory": "子分类",
    "subtract": "相减",
    "succeed": "成功",
    "success": "成功",
    "sum": "合计",
    "sunlit": "受日照",
    "sunrise": "日出",
    "sunset": "日落",
    "symbol": "符号",
    "system": "系统",
    "table": "表",
    "tag": "标签",
    "tame": "驯服",
    "target": "目标",
    "task": "任务",
    "tasks": "任务",
    "technique": "招式",
    "temp": "温度",
    "temperature": "温度",
    "terrain": "地形",
    "text": "文本",
    "thermal": "热损伤",
    "thickness": "厚度",
    "thirst": "口渴",
    "threshold": "阈值",
    "throw": "投掷",
    "tick": "结算",
    "tile": "方格",
    "tiles": "方格",
    "tileset": "贴图集",
    "time": "时间",
    "timer": "计时器",
    "title": "标题",
    "to": "到",
    "toggle": "切换",
    "token": "令牌",
    "tool": "工具",
    "tools": "工具",
    "top": "顶部",
    "topic": "对话主题",
    "total": "总数",
    "trade": "交易",
    "trail": "小径",
    "trait": "特性",
    "traits": "特性",
    "transfer": "转移",
    "transform": "变形",
    "transformation": "变形",
    "translate": "翻译",
    "translated": "已翻译",
    "transparent": "透明",
    "trap": "陷阱",
    "traps": "陷阱",
    "trigger": "触发",
    "tripoint": "三维坐标",
    "truncated": "已截断",
    "trust": "信任度",
    "turn": "回合",
    "turns": "回合数",
    "type": "类型",
    "types": "类型",
    "uid": "唯一编号",
    "uncraft": "拆解",
    "unequip": "卸下",
    "unit": "单位",
    "units": "单位",
    "update": "更新",
    "updated": "已更新",
    "upgrade": "升级",
    "upgraded": "已进化",
    "upsert": "更新或新建",
    "use": "使用",
    "used": "已使用",
    "using": "使用",
    "valid": "是否有效",
    "value": "值",
    "values": "数值",
    "var": "变量",
    "variable": "变量",
    "variables": "变量",
    "vector": "向量",
    "vehicle": "载具",
    "vehicles": "载具",
    "version": "版本",
    "via": "通过",
    "visible": "可见",
    "vitamin": "维生素",
    "vitamins": "维生素",
    "volume": "体积",
    "warmth": "保暖值",
    "water": "水",
    "watertight": "防水密封",
    "weapon": "武器",
    "wear": "穿戴",
    "wears": "穿着",
    "weather": "天气",
    "weight": "重量",
    "wet": "潮湿",
    "when": "条件",
    "whitelist": "白名单",
    "width": "宽度",
    "wield": "手持",
    "wielded": "手持的",
    "wind": "风力",
    "windpower": "风力",
    "with": "带",
    "widget": "界面组件",
    "world": "世界",
    "wound": "伤口",
    "wounds": "伤口",
    "write": "写入",
    "zone": "区域",
    "zones": "区域",
}

CLASS_PREFIX_LABELS_ZH: tuple[tuple[str, str], ...] = (
    ("Static", "静态配置表"),
    ("Ordered", "有序数据定义"),
    ("Platform", "平台辅助结构"),
    ("Item", "物品相关类型"),
    ("Recipe", "配方相关类型"),
    ("Monster", "怪物相关类型"),
    ("Mutation", "突变相关类型"),
    ("Bionic", "仿生插件相关类型"),
    ("Spell", "法术相关类型"),
    ("Npc", "NPC 相关类型"),
    ("Vehicle", "载具相关类型"),
    ("Map", "地图相关类型"),
    ("Overmap", "大地图相关类型"),
    ("Region", "区域生成相关类型"),
    ("Weather", "天气相关类型"),
    ("Dialogue", "对话相关类型"),
    ("Effect", "状态效果相关类型"),
    ("Ammo", "弹药相关类型"),
    ("Faction", "派系相关类型"),
    ("Mission", "任务相关类型"),
    ("Ccb", "平台接口或数据结构"),
)

CLASS_RE = re.compile(r"^---@class\s+([^\s:]+)(?:\s*:\s*(.+?))?\s*$")
ALIAS_RE = re.compile(r"^---@alias\s+(\S+)(?:\s+(.*))?$")
FIELD_RE = re.compile(r"^---@field\s+(\S+)\s*(.*)$")
PARAM_RE = re.compile(r"^---@param\s+(\S+)\s*(.*)$")
RETURN_RE = re.compile(r"^---@return\s+(.*)$")
OPERATOR_RE = re.compile(r"^---@operator\s+(.*)$")
FUNC_RE = re.compile(r"^function\s+([A-Za-z0-9_]+)([.:])([A-Za-z0-9_]+)\(([^)]*)\)\s*end\s*$")
TAG_RE = re.compile(r"<([A-Za-z_][A-Za-z0-9_,| ]*)>")

CORE_CLASSES = frozenset(
    {
        "CcbPlatformV1",
        "ModDefinition",
        "ModDefinitionOptions",
        "CcbResult",
        "CcbPlatformResultError",
        "GameHandle",
        "GameId",
        "GameEnum",
        "PointCoord",
        "TripointCoord",
        "TimeDuration",
        "TimePoint",
        "UnitValue",
        "LocalizedText",
        "NullValue",
        "CcbHandlesApi",
        "CcbPlatformBubbleMapSquarePayload",
        "CcbPlatformAbsoluteMapSquarePayload",
    }
)

STATE_TASKS_PRES_CLASSES = frozenset(
    {
        "CcbPlatformState",
        "CcbPlatformStateScope",
        "CcbPlatformStateKeyPage",
        "CcbPlatformTasks",
        "PlatformTaskPayload",
        "PlatformTaskMigration",
        "CcbPlatformTaskSnapshot",
        "CcbPlatformTaskPage",
        "CcbPlatformTaskParticipantDescriptor",
        "CcbPlatformPresentation",
        "PlatformCanvasOptions",
        "PlatformCanvasContext",
        "PlatformChoice",
        "PlatformTextInputOptions",
        "PlatformInteractionTextInputOptions",
        "PlatformInteractionTextInputResult",
        "PlatformInteractionNumberInputResult",
    }
)

CONTENT_EXTRA_CLASSES = frozenset(
    {
        "CcbPlatformContent",
        "ScriptMapgenContext",
        "MapgenPatch",
        "MapgenTransactionError",
        "MapgenTransactionResult",
        "MapgenTransactionFootprint",
        "MapgenUpdateToken",
        "MapTileToken",
        "OvermapTileToken",
        "ZoneToken",
        "StaticWidgetConditions",
    }
)

RUNTIME_EXTRA_CLASSES = frozenset(
    {
        "CcbPlatformRuntime",
        "CcbPlatformNativeEventsApi",
        "CcbPlatformNativeEvent",
        "PlatformNativeEventPayload",
        "PlatformNativeEventParticipant",
        "CcbNativeEventCreature",
        "CcbNativeHookOptions",
        "PlatformCallEocOptions",
        "PlatformAvatarDeathPayload",
        "PlatformCharacterRecurringPayload",
        "ItemUseContext",
        "ComputerAccessContext",
        "CcbTileExamineContext",
        "CcbTrapTriggerContext",
        "CcbMartialArtPhaseContext",
        "CcbNpcDeathContext",
        "CcbNpcShopConditionContext",
        "ActivityPolicyResult",
        "CcbTechniqueTargetSnapshot",
        "CcbTechniquePositionPlan",
        "CcbTechniqueGrapplePlan",
        "CcbTechniqueCombatContext",
        "CcbTechniqueApplicationContext",
    }
)

SERVICE_EXTRA_CLASSES = frozenset(
    {
        "CampBlueprintNeeds",
        "CampBlueprintOptions",
        "CampBlueprintToken",
        "CampExpansionToken",
        "CampMigrationOptions",
        "CampTaskToken",
        "HordeEntityToken",
        "LegacyHordeToken",
        "MissionToken",
        "TradeQuoteToken",
        "CcbBionicsApi",
        "CcbInventoryApi",
        "CcbMartialArtsApi",
        "CcbMoraleApi",
        "CcbRecipesApi",
        "CcbAchievementsApi",
        "CcbRandomApi",
    }
)

TEXT = {
    "zh_CN": {
        "portal_link": "Mod API 首页",
        "cheatsheet_link": "常用写法速查",
        "hooks_link": "游戏事件列表",
        "overview_link": "10 分钟跑通脚本",
        "index_link": "全部类与函数索引",
        "tutorial_label": "配套教程",
        "nav_title": "相关分卷",
        "quick_lookup_title": "本页包含的子模块",
        "az_jump_label": "按字母跳转",
        "domain_index_title": "常用配置选项与辅助类型分类",
        "domain_index_headers": ("分类", "类型数", "代表类型"),
        "hooks_sdk_index_title": "跨 Mod 钩子工具索引",
        "hooks_sdk_index_headers": ("符号", "类型", "跳转位置"),
        "content_group_headers": ("分组", "方法数", "什么时候用", "常用例子"),
        "content_table_headers": ("函数", "传入配置表", "说明"),
        "runtime_quick_headers": ("函数", "参数", "返回值", "用途"),
        "service_cat_headers": ("玩法分类", "所在分卷", "包含子模块"),
        "service_vol_headers": ("子模块", "用途说明", "函数数"),
        "dialogue_quick_title": "对话系统常用入口",
        "stp_quick_title": "存档数据、定时任务与弹窗一览",
        "entrypoint_title": "怎么引入 `ccb`",
        "root_fields_title": "`ccb` 顶层入口与字段（共 {count} 项）",
        "native_roots_title": "引擎内置接口一览（C++）",
        "native_collapse_summary": "仅面向引擎开发者：展开查看全部 {count} 个 C++ 导出入口位置",
        "fields_collapse_summary": "展开查看全部 {count} 个配置字段",
        "core_aliases_title": "常用类型别名",
        "core_classes_title": "核心类型说明",
        "services_directory_title": "按功能查找子模块",
        "classes_section_title": "模块与函数详解",
        "helper_structs_title": "参数与返回值结构表",
        "aliases_title": "类型别名",
        "volume_summary_title": "各分卷收录一览",
        "class_index_title": "全部类型（按 A–Z 排序）",
        "func_index_title": "全部函数（按 A–Z 排序）",
        "remaining_classes_title": "配置选项表与其余辅助类型",
        "fields_heading": "字段",
        "operators_heading": "运算符",
        "methods_heading": "函数与方法",
        "params_label": "参数",
        "returns_label": "返回值",
        "example_label": "常见用法",
        "no_params": "无需传参",
        "no_return": "无返回值（仅执行操作）",
        "field_headers": ("字段", "类型", "说明"),
        "method_headers": ("函数写法", "参数", "返回值", "说明"),
        "root_headers": ("属性", "类型", "所属分卷", "用途说明"),
        "native_headers": ("Lua 名称", "C++ 类型", "注册函数", "源码位置"),
        "service_dir_headers": ("子模块", "用途说明", "函数数", "类型"),
        "quick_entry_headers": ("入口", "类型", "函数数"),
        "vol_sum_headers": ("分卷", "类型数", "函数数"),
        "alias_headers": ("别名", "定义", "源码行"),
        "cls_idx_headers": ("类型名", "所属分卷", "继承自", "字段数", "函数数", "源码行"),
        "fn_idx_headers": ("函数", "所属类型", "所属分卷", "返回值", "源码行"),
        "inherits": "继承",
        "source_line": "类型定义",
        "none": "—",
        "optional": "可选",
        "required": "必填",
        "kind_class": "类型",
        "kind_function": "函数",
        "entrypoint_desc": (
            "在 Mod 文件顶部写 `{req}` 就能拿到全部功能（根类型 `{root_class}`，"
            "`platform_version = 1`）。平台不会往全局环境里乱加变量（`global_tables = {globals}`）。"
        ),
        "native_desc": (
            "引擎 C++ 代码直接向 Lua 提供了 **{export_roots}** 个接口入口"
            "（分布于 **{reg_files}** 个源码文件），方便排查某个接口底层在哪里实现。"
        ),
        "volume_intros": {
            "entrypoint-and-core": (
                "本页介绍怎么用 `require(\"ccb\")` 启动 Mod，以及最常用的基础类型："
                "操作结果 `CcbResult`、临时句柄 `GameHandle`、坐标、时间和单位。"
            ),
            "content": (
                "本页收录 `ccb.content` 下的全部接口：新建物品/怪物、修改原版内容、编写地图补丁。"
                "规律一致的构建器与 `define_*` / `edit_*` / `upsert_*` 已按组打包成紧凑表格，"
                "常用辅助函数附完整说明和例子。"
            ),
            "runtime-and-events": (
                "本页收录 `ccb.runtime` 下的回调函数注册、事件监听，以及各事件传进来的参数结构。"
            ),
            "services": (
                "写日常玩法逻辑时，主要用 `ccb.services` 下的 68 个子模块（改血量、查背包、"
                "加 Buff、刷物品、看天气、算轨道等等），外加 22 个快捷函数。"
                "下面按玩法分好 6 个主题页，点进去就是对应的说明、例子和函数列表。"
            ),
            "services-characters": (
                "管理角色血量、饥渴、伤口、技能、专长、突变、仿生插件、成就与活动。"
            ),
            "services-combat": (
                "查询周围生物和怪物、处理伤害与状态效果、施放法术、切换武术流派、刷怪与尸潮。"
            ),
            "services-items": (
                "查看和转移背包物品、穿脱装备、学会配方、开始制作、查询材料与交易结算。"
            ),
            "services-world": (
                "修改地形与地图、运行地图生成、搜索大地图、传送、操控载具、调节天气、计算轨道与坐标。"
            ),
            "services-npcs": (
                "管理 NPC、派系好感、跟随队友、玩家营地、任务板、交互菜单、背景故事和文本片段。"
            ),
            "services-utility": (
                "时间与单位、随机数、常量与枚举、读写变量、序列化、提示消息、音效、贴图和设置查询。"
            ),
            "dialogue": (
                "在 `main.lua` 中动态注册或扩展 NPC 对话主题，并查询静态对话自带的检查条件与动作。"
            ),
            "state-tasks-presentation": (
                "跨存档保存数据（`ccb.state`）、过几回合自动执行任务（`ccb.tasks`）、"
                "以及弹出选项框、输入框和画布窗口（`ccb.presentation`）。"
            ),
            "class-index": (
                "记不清某个类型或函数在哪个分卷？直接在下面的 A–Z 列表里按首字母找就行。"
                "页底也附上了各类配置选项表的字段说明。"
            ),
        },
        "services_contract_note": (
            "**小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；"
            "`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 "
            "`{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。"
        ),
        "services_top_methods_title": "`ccb.services` 顶层快捷函数",
        "runtime_hooks_note": (
            "想看全部 62 个引擎事件、跨 Mod 扩展钩子（`require(\"ccb_hooks\")`）"
            "和 `std.*` 工具函数，请看 [游戏事件列表](../hooks-reference.md) "
            "与 [钩子进阶与工具库](native-hooks.md)。"
        ),
        "dialogue_note": (
            "用 `.data.lua` 写静态对话（`ccb.content.define_dialogue_topic`）、"
            "内置条件、动作和界面组件的完整列表，见 [对话条件与动作列表](declarative-dialogue.md)。"
        ),
    },
    "en": {
        "portal_link": "Mod API Overview",
        "cheatsheet_link": "Quick Cheatsheet",
        "hooks_link": "Game Events & Hooks",
        "overview_link": "Script Quickstart",
        "index_link": "A–Z Class & Function Index",
        "tutorial_label": "Tutorials",
        "nav_title": "Volumes",
        "quick_lookup_title": "Modules in this Page",
        "az_jump_label": "Jump A–Z",
        "domain_index_title": "Config Option & Helper Categories",
        "domain_index_headers": ("Category", "Types", "Examples"),
        "hooks_sdk_index_title": "Cross-Mod Hook SDK Index",
        "hooks_sdk_index_headers": ("Symbol", "Kind", "Link"),
        "content_group_headers": ("Group", "Methods", "When to use it", "Examples"),
        "content_table_headers": ("Function", "Options / Input", "Summary"),
        "runtime_quick_headers": ("Function", "Parameters", "Returns", "What it does"),
        "service_cat_headers": ("Area", "Page", "Sub-modules"),
        "service_vol_headers": ("Sub-module", "What it does", "Functions"),
        "dialogue_quick_title": "Main Dialogue Entrypoints",
        "stp_quick_title": "Saved Data, Timers & UI at a Glance",
        "entrypoint_title": "How to load `ccb`",
        "root_fields_title": "Top-level entries on `ccb` ({count} fields)",
        "native_roots_title": "Built-in Engine Interfaces (C++)",
        "native_collapse_summary": (
            "For engine contributors: expand all {count} C++ export entrypoints"
        ),
        "fields_collapse_summary": "Expand all {count} configuration fields",
        "core_aliases_title": "Common Type Aliases",
        "core_classes_title": "Core Types",
        "services_directory_title": "Browse Sub-modules by Topic",
        "classes_section_title": "Modules & Functions",
        "helper_structs_title": "Option & Snapshot Tables",
        "aliases_title": "Type Aliases",
        "volume_summary_title": "What is in each volume",
        "class_index_title": "All Types (A–Z)",
        "func_index_title": "All Functions (A–Z)",
        "remaining_classes_title": "Config Option Tables & Helper Types",
        "fields_heading": "Fields",
        "operators_heading": "Operators",
        "methods_heading": "Functions & Methods",
        "params_label": "Parameters",
        "returns_label": "Returns",
        "example_label": "Example",
        "no_params": "None",
        "no_return": "Nothing (side-effect only)",
        "field_headers": ("Field", "Type", "Description"),
        "method_headers": ("Signature", "Parameters", "Returns", "Description"),
        "root_headers": ("Field", "Type", "Volume", "What it does"),
        "native_headers": ("Lua Name", "C++ Type", "Installer", "Source"),
        "service_dir_headers": ("Sub-module", "What it does", "Functions", "Type"),
        "quick_entry_headers": ("Entrypoint", "Type", "Functions"),
        "vol_sum_headers": ("Volume", "Types", "Functions"),
        "alias_headers": ("Alias", "Definition", "Source Line"),
        "cls_idx_headers": ("Type", "Volume", "Inherits", "Fields", "Functions", "Source Line"),
        "fn_idx_headers": ("Function", "Owner", "Volume", "Returns", "Source Line"),
        "inherits": "Inherits",
        "source_line": "Defined at",
        "none": "—",
        "optional": "optional",
        "required": "required",
        "kind_class": "class",
        "kind_function": "function",
        "entrypoint_desc": (
            "Write `{req}` at the top of any Mod file to get started (root type `{root_class}`, "
            "`platform_version = 1`). No extra globals are added (`global_tables = {globals}`)."
        ),
        "native_desc": (
            "The C++ engine exposes **{export_roots}** Lua entrypoints directly "
            "(spread across **{reg_files}** source files) if you ever want to see where "
            "an API lives under the hood."
        ),
        "volume_intros": {
            "entrypoint-and-core": (
                "How to load `require(\"ccb\")` and use the handful of building-block types: "
                "operation results (`CcbResult`), temporary handles (`GameHandle`), "
                "coordinates, time values, and units."
            ),
            "content": (
                "Everything under `ccb.content` for adding items and monsters, editing vanilla "
                "content, and writing mapgen patches. Uniform builders, `define_*`, `edit_*`, and "
                "`upsert_*` families are grouped into compact tables; helper functions keep "
                "full cards."
            ),
            "runtime-and-events": (
                "Everything under `ccb.runtime` for registering named callbacks, listening to "
                "game events, hooking engine actions, and inspecting event data."
            ),
            "services": (
                "Your day-to-day gameplay toolbox: 68 `ccb.services.*` sub-modules organized into "
                "6 topic pages, plus 22 top-level shortcut functions right below."
            ),
            "services-characters": (
                "Character HP, needs, wounds, vitamins, skills, mutations, bionics, and activities."
            ),
            "services-combat": (
                "Nearby creatures, monsters, damage, status effects, spells, martial arts, spawns, "
                "and hordes."
            ),
            "services-items": (
                "Inventory paging, moving items, equipping gear, recipes, crafting, requirements, "
                "and trade."
            ),
            "services-world": (
                "Local maps, mapgen, overmap search, teleportation, vehicles, weather, zones, "
                "orbits, and coordinates."
            ),
            "services-npcs": (
                "NPCs, factions, followers, basecamps, missions, prompts, lore, and text snippets."
            ),
            "services-utility": (
                "Time, units, randomness, constants, enums, variables, serde, messages, sound, "
                "tilesets, and queries."
            ),
            "dialogue": (
                "Register or extend NPC dialogue topics in `main.lua`, plus built-in checks and "
                "actions for static dialogue files."
            ),
            "state-tasks-presentation": (
                "Three essentials for interactive Mods: saving data (`ccb.state`), turn timers "
                "(`ccb.tasks`), and menus, prompts, or a mini canvas (`ccb.presentation`)."
            ),
            "class-index": (
                "Not sure which page a type or function lives in? Jump straight to its starting "
                "letter below. Config option table fields are listed at the end."
            ),
        },
        "services_contract_note": (
            "**Quick tip:** Most action calls return a `CcbResult` with `ok = true/false`. "
            "Queries like `nearby` / `visible_monsters` return a plain list on success, and "
            "`{ ok = false, error = ... }` only on error. See "
            "[Return Values & Pitfalls](services-contracts.md)."
        ),
        "services_top_methods_title": "Top-level `ccb.services` shortcuts",
        "runtime_hooks_note": (
            "For all 62 engine events, cross-Mod hooks (`require(\"ccb_hooks\")`), and the "
            "`std.*` helper modules, visit [Game Events & Hooks](../hooks-reference.md) "
            "and [Hooks & Std Modules](native-hooks.md)."
        ),
        "dialogue_note": (
            "For static `.data.lua` dialogue (`ccb.content.define_dialogue_topic`), built-in "
            "checks, actions, and widgets, see "
            "[Dialogue Conditions & Actions](declarative-dialogue.md)."
        ),
    },
}

SERVICE_DESCRIPTIONS: dict[str, tuple[str, str]] = {
    "lore": (
        "记录和查询玩家已读过的背景故事片段",
        "Track and query lore snippets the player knows",
    ),
    "native_events": (
        "手动触发一个游戏事件通知",
        "Emit a native game event notification",
    ),
    "snippets": (
        "读取、抽选并展开文本片段库内容",
        "Look up, pick, and expand text snippets",
    ),
    "text": (
        "按说话人、物品和语境展开动态文本",
        "Expand dynamic text for speakers, items, and context",
    ),
    "tileset": (
        "查询上限或注册自定义贴图集条目",
        "Query limits or register custom tileset entries",
    ),
    "achievements": (
        "标记某项成就为已完成",
        "Mark an achievement as completed",
    ),
    "activities": (
        "安排角色拾取、丢弃、阅读或 NPC 工作等活动",
        "Queue actions like pickup, drop, read, or NPC jobs",
    ),
    "addictions": (
        "查询和调整角色的成瘾状态与定义",
        "Inspect and update character addictions and definitions",
    ),
    "bionics": (
        "查询、安装、移除或开关仿生插件",
        "List, install, remove, and toggle bionics (CBMs)",
    ),
    "camps": (
        "创建、管理玩家营地、成员和任务板",
        "Create and manage player basecamps, workers, and boards",
    ),
    "characters": (
        "读写角色血量、受伤、治疗、属性与快照",
        "Read and change character HP, damage, healing, and stats",
    ),
    "constants": (
        "读取游戏常量快照",
        "Read a snapshot of game constants",
    ),
    "coords": (
        "创建和转换各类地图坐标、线段与区域",
        "Create and convert map points, lines, boxes, and areas",
    ),
    "crafting": (
        "让角色直接开始指定配方的制作",
        "Start crafting a given recipe for a character",
    ),
    "creatures": (
        "查询附近生物、视野、属性并处理伤害治疗",
        "Find nearby creatures, check flags, and heal or hurt them",
    ),
    "effects": (
        "添加、查询、调整和移除 Buff/负面效果",
        "Add, query, adjust, and remove buffs and status effects",
    ),
    "enums": (
        "查询枚举类型、合法值与说明",
        "Inspect game enum types, allowed values, and notes",
    ),
    "factions": (
        "查询和修改派系信息、成员、声望与关系",
        "Query and edit factions, members, reputation, and ties",
    ),
    "followers": (
        "列出、添加或移除跟随队伍的成员",
        "List, add, or remove companion followers",
    ),
    "handles": (
        "获取主角等对象的临时句柄（GameHandle）",
        "Get the player's temporary handle (`GameHandle`)",
    ),
    "interaction": (
        "弹出确认框、菜单、文字或数字输入框",
        "Show confirm dialogs, menus, and text or number prompts",
    ),
    "hordes": (
        "查询、生成和警戒大地图尸潮",
        "Query, spawn, and alert overmap hordes",
    ),
    "inventory": (
        "查询角色手持物品及是否穿着指定装备",
        "Check what a character is wielding or wearing",
    ),
    "items": (
        "翻页查背包、转移物品、改属性、开关标志和激活",
        "List, transfer, inspect, update, and activate items",
    ),
    "item_categories": (
        "读取或修改物品分类的刷新倍率",
        "Read or adjust spawn rates for item categories",
    ),
    "martial_arts": (
        "查询、切换武术流派与招式信息",
        "Browse, switch, and trigger martial arts and techniques",
    ),
    "messages": (
        "向消息栏发送提示并读取近期日志",
        "Post log messages and inspect recent message history",
    ),
    "missions": (
        "查询、预留、分配任务及修改期限",
        "Browse, reserve, assign, and update missions",
    ),
    "mods": (
        "查询当前存档启用了哪些 Mod",
        "Check which Mods are active in the current save",
    ),
    "morale": (
        "为角色添加或移除士气影响",
        "Add or remove morale modifiers on a character",
    ),
    "mapgen": (
        "定义、应用或预约地图生成补丁与调色板",
        "Define, apply, or schedule map generation patches",
    ),
    "map": (
        "查看、修改当前地图格地形与陷阱",
        "Inspect and edit local map tiles and traps",
    ),
    "mutations": (
        "查询和修改角色的突变与特性",
        "Inspect and update character mutations and traits",
    ),
    "needs": (
        "读写饥饿、口渴、热量、疼痛与士气",
        "Read and change hunger, thirst, calories, pain, and morale",
    ),
    "npcs": (
        "管理 NPC 属性、命令、医疗、训练、对话与队伍",
        "Manage NPCs, orders, medical care, training, and dialogue",
    ),
    "options": (
        "读取游戏设置项当前取值",
        "Read current game option values",
    ),
    "overmap": (
        "搜索大地图地点、最近城市、营地并编辑地块",
        "Search overmap tiles, nearest cities, and edit overmap data",
    ),
    "proficiencies": (
        "查询、授予、移除或推进专长进度",
        "Browse, grant, remove, or train character proficiencies",
    ),
    "progression": (
        "随机授予一项尚未拥有的进度项",
        "Grant a random missing progression unlock",
    ),
    "random": (
        "生成确定性随机整数、小数、概率判定与抽样",
        "Roll deterministic random numbers, chances, and samples",
    ),
    "recipes": (
        "查询配方清单、前置条件并让角色学会或遗忘",
        "Browse recipes and teach or forget them for a character",
    ),
    "relocation": (
        "传送角色、物品、切换大地图坐标或维度",
        "Teleport characters or items and travel across maps",
    ),
    "requirements": (
        "查询制作与建造所需的材料要求表",
        "Inspect crafting and construction requirement lists",
    ),
    "registry": (
        "读取游戏里已注册的内容定义与版本信息",
        "Look up registered game content definitions and counts",
    ),
    "safety": (
        "读取当前安全检查与上限快照",
        "Read safety limits and state snapshots",
    ),
    "serde": (
        "把简单 Lua 数据编码或解码成可保存格式",
        "Encode and decode simple Lua data for storage",
    ),
    "skills": (
        "查询、设置技能等级并增加练习经验",
        "Read or change skill levels and grant practice",
    ),
    "sound": (
        "播放音效、环境音或发出带位置的声音",
        "Play sound effects, ambient audio, or world noises",
    ),
    "space": (
        "计算轨道、地月位置、转移规划、辐射与通视",
        "Compute orbits, Moon position, transfers, radiation, and sight",
    ),
    "monsters": (
        "查找附近怪物、改血量、放法术与调整敌友态度",
        "Find nearby monsters, change HP, cast spells, or set attitude",
    ),
    "spawns": (
        "从怪物组或配置表在地图上刷出怪物与 NPC",
        "Spawn monsters, hallucinations, or NPCs from groups",
    ),
    "spells": (
        "查询、学习法术并调整法术经验与等级",
        "Browse, learn, level up, and cast spells",
    ),
    "statistics": (
        "查询统计项、事件记录与玩家得分",
        "Inspect game stats, event logs, and scores",
    ),
    "targeting": (
        "让玩家在地图上点选格、方向或区域",
        "Ask the player to pick a tile, direction, or area on the map",
    ),
    "time": (
        "创建时长、读取当前时间并快进游戏时钟",
        "Create durations, read the clock, and advance game time",
    ),
    "trade": (
        "发起交易、询价并结算买卖订单",
        "Open trades, quote prices, and commit exchanges",
    ),
    "types": (
        "构造带类型检查的 ID（物品、怪物、效果等）",
        "Build typed IDs for items, monsters, effects, and more",
    ),
    "units": (
        "创建和查询重量、体积等游戏数值单位",
        "Create and list weight, volume, and other game units",
    ),
    "variables": (
        "读写全局、角色或对话上下文变量",
        "Read and write global, character, or dialogue variables",
    ),
    "vehicles": (
        "查询载具部件、燃料并修改车速或开关部件",
        "Inspect vehicle parts and fuel, change speed, or toggle parts",
    ),
    "vitamins": (
        "查询和调整角色维生素水平与定义",
        "Read and change character vitamin levels and definitions",
    ),
    "environment_models": (
        "计算电离层、对流层与近地轨道环境模型",
        "Query ionosphere, troposphere, and low-Earth-orbit models",
    ),
    "weather": (
        "查询当前天气与预报，或覆盖温湿度和风力",
        "Check weather and forecasts, or override temp and wind",
    ),
    "wounds": (
        "查询、增删伤口并保存或恢复热损伤快照",
        "Inspect, add, or remove wounds and save thermal snapshots",
    ),
    "world": (
        "刷物品、查视线、光亮、场强、车辆与地形区域",
        "Spawn items, check line of sight, light, fields, and objects",
    ),
    "zones": (
        "创建、移动、开关或删除地图功能区域",
        "Create, move, toggle, or delete map zones",
    ),
    "gameplay": (
        "按分类访问游戏字符串、Mod、环境与选项查询",
        "Shortcuts for string, Mod, environment, and option queries",
    ),
    "equipment": (
        "手持武器、穿戴或脱下装备并收起武器",
        "Wield, wear, unequip, or stow gear on a character",
    ),
}

CONTENT_GROUP_LABELS = {
    "zh_CN": {
        "constructors": "链式内容构建器（`main.lua`）",
        "define": "`define_*` 静态定义（`.data.lua`）",
        "edit": "`edit_*` 修改已有内容",
        "upsert": "`upsert_*` 有则改、无则加",
        "other": "文字翻译与辅助函数",
    },
    "en": {
        "constructors": "Chainable Builders (`main.lua`)",
        "define": "`define_*` Static Configs (`.data.lua`)",
        "edit": "`edit_*` Edit Existing Content",
        "upsert": "`upsert_*` Update or Create",
        "other": "Translation & Helper Functions",
    },
}


CONTENT_GROUP_DESC = {
    "zh_CN": {
        "constructors": "在 `main.lua` 里用链式写法新建物品、配方、怪物等",
        "define": "在 `*.data.lua` 静态配置文件里直接定义游戏内容",
        "edit": "只改你想动的字段，不影响其他内容",
        "upsert": "已有同名 ID 就更新，没有就新建一份",
        "other": "支持多语言翻译的文字、地图补丁与通用注册函数",
    },
    "en": {
        "constructors": "Build items, recipes, monsters, and more in `main.lua`",
        "define": "Define game content in `*.data.lua` static config files",
        "edit": "Tweak only the fields you care about without replacing the rest",
        "upsert": "Update an entry if its ID exists, or create a new one",
        "other": "Translatable text helpers, mapgen patches, and registration helpers",
    },
}

TUTORIAL_LINKS: dict[str, list[tuple[str, str, str]]] = {
    "entrypoint-and-core": [
        ("mods/index.md", "Mod 教程目录", "Mod Tutorials"),
        ("mods/quickstart.md", "10 分钟做出第一个 Mod", "10-Minute Quickstart"),
        ("mods/layout-and-loading.md", "Mod 目录与加载规则", "Mod Layout & Load Rules"),
    ],
    "content": [
        ("mods/content-data-lua.md", "普通物品、工具与批量配置", "Items, Tools & Static Data"),
        ("mods/weapons-guns-and-ammo.md", "武器、枪械与弹药弹匣", "Weapons, Guns & Ammo"),
        ("mods/editing-vanilla-and-i18n.md", "修改原版与多语言", "Editing Vanilla & Localization"),
    ],
    "runtime-and-events": [
        ("mods/native-hooks-and-events.md", "事件钩子、存档迁移与联机", "Hooks, Save State & Co-op"),
        ("mods/debugging-and-testing.md", "调试、热重载、补全与测试", "Debug, Hot-Reload & Testing"),
    ],
    "services": [
        ("mods/scripting-and-services.md", "角色属性、技能与日常活动", "Character Stats, Skills & Actions"),
        ("mods/index.md", "Mod 教程目录", "Mod Tutorials"),
    ],
    "services-characters": [
        ("mods/scripting-and-services.md", "角色属性、技能与日常活动", "Character Stats, Skills & Actions"),
        ("mods/food-medicine-and-wounds.md", "食物医药、生理与伤口医疗", "Food, Medicine, Needs & Wounds"),
        ("mods/effects-mutations-and-bionics.md", "状态效果、突变与仿生插件", "Effects, Mutations & Bionics"),
    ],
    "services-combat": [
        ("mods/spells-and-martial-arts.md", "法术系统、附魔与武术流派", "Spells, Enchantments & Martial Arts"),
        ("mods/monsters-loot-and-hordes.md", "怪物、掉落表与大地图尸潮", "Monsters, Loot Tables & Hordes"),
    ],
    "services-items": [
        ("mods/armor-and-pockets.md", "护甲穿戴与多口袋容器", "Armor & Multi-Pocket Gear"),
        ("mods/recipes-and-construction.md", "合成配方、拆解与建造", "Recipes, Disassembly & Building"),
    ],
    "services-world": [
        ("mods/local-map-and-mapgen.md", "局部地图、坐标与建筑生成", "Local Map, Coords & Mapgen"),
        ("mods/overmap-zones-and-weather.md", "大地图、功能区与天气气候", "Overmap, Zones & Weather"),
        ("mods/vehicles-and-space.md", "载具改装与近地轨道太空", "Vehicles & Orbital Space"),
    ],
    "services-npcs": [
        ("mods/npcs-factions-and-camps.md", "NPC、队友、派系与营地", "NPCs, Followers, Factions & Camps"),
        ("mods/dialogue-and-mapgen.md", "对话树、动态台词与任务链", "Dialogue Trees, Lore & Missions"),
    ],
    "services-utility": [
        ("mods/layout-and-loading.md", "Mod 目录与加载规则", "Mod Layout & Load Rules"),
        ("mods/ui-canvas-and-media.md", "弹窗菜单、画布与音效贴图", "Menus, Canvas UI & Sound"),
    ],
    "dialogue": [
        ("mods/dialogue-and-mapgen.md", "对话树、动态台词与任务链", "Dialogue Trees, Lore & Missions"),
        ("mods/npcs-factions-and-camps.md", "NPC、队友、派系与营地", "NPCs, Followers, Factions & Camps"),
    ],
    "state-tasks-presentation": [
        ("mods/ui-canvas-and-media.md", "弹窗菜单、画布与音效贴图", "Menus, Canvas UI & Sound"),
        ("mods/native-hooks-and-events.md", "事件钩子、存档迁移与联机", "Hooks, Save State & Co-op"),
    ],
    "class-index": [
        ("mods/index.md", "Mod 教程目录", "Mod Tutorials"),
    ],
    "hooks-reference": [
        ("mods/native-hooks-and-events.md", "事件钩子、存档迁移与联机", "Hooks, Save State & Co-op"),
        ("mods/debugging-and-testing.md", "调试、热重载、补全与测试", "Debug, Hot-Reload & Testing"),
    ],
}

SERVICE_TOPIC_GROUPS: list[tuple[str, str, str, tuple[str, ...]]] = [
    (
        "services-characters",
        "角色与属性",
        "Characters & Stats",
        (
            "handles", "characters", "needs", "wounds", "vitamins", "addictions",
            "morale", "skills", "proficiencies", "mutations", "bionics",
            "activities", "progression", "achievements", "statistics",
        ),
    ),
    (
        "services-combat",
        "战斗、怪物与法术",
        "Combat, Monsters & Spells",
        (
            "creatures", "monsters", "effects", "spells", "martial_arts",
            "targeting", "spawns", "hordes",
        ),
    ),
    (
        "services-items",
        "物品、背包与交易",
        "Items, Inventory & Trade",
        (
            "items", "inventory", "equipment", "crafting", "recipes",
            "requirements", "trade", "item_categories",
        ),
    ),
    (
        "services-world",
        "世界、地图与载具",
        "World, Maps & Vehicles",
        (
            "world", "map", "mapgen", "overmap", "relocation", "vehicles",
            "weather", "zones", "space", "environment_models", "coords",
        ),
    ),
    (
        "services-npcs",
        "NPC、派系与任务",
        "NPCs, Factions & Missions",
        (
            "npcs", "factions", "followers", "camps", "missions",
            "interaction", "lore", "snippets", "text",
        ),
    ),
    (
        "services-utility",
        "时间、弹窗与工具",
        "Time, UI & Utilities",
        (
            "time", "units", "random", "constants", "variables", "enums",
            "types", "registry", "serde", "mods", "options", "safety",
            "messages", "sound", "tileset", "gameplay", "native_events",
        ),
    ),
]

SERVICE_VOLUME_EXAMPLES: dict[str, tuple[str, str, str, str]] = {
    "services": (
        "快速开始：拿主角句柄并发送一条消息",
        "Quick start: grab the player handle and post a message",
        "local ccb = require(\"ccb\")\n"
        "-- 获取当前控制主角的临时句柄，未进入存档时返回无效句柄\n"
        "local avatar = ccb.services.handles.avatar()\n"
        "if avatar and avatar:is_valid() then\n"
        "    -- 向左下角日志输出当前回合数提示\n"
        "    ccb.services.message(\"Mod 已就绪！当前回合：\" .. ccb.services.turn())\n"
        "end",
        "local ccb = require(\"ccb\")\n"
        "-- Grab a temporary handle to the active avatar (invalid before world load)\n"
        "local avatar = ccb.services.handles.avatar()\n"
        "if avatar and avatar:is_valid() then\n"
        "    -- Print the current turn counter to the message log\n"
        "    ccb.services.message(\"Mod ready! Current turn: \" .. ccb.services.turn())\n"
        "end",
    ),
    "services-characters": (
        "检查并提高主角的某个技能等级",
        "Read the player's current stats and grant skill practice",
        "local ccb = require(\"ccb\")\n"
        "-- 先取主角句柄并校验有效性\n"
        "local avatar = ccb.services.handles.avatar()\n"
        "if avatar and avatar:is_valid() then\n"
        "    -- 为生存（survival）技能增加 120 点练习经验，并检查 res.ok\n"
        "    local res = ccb.services.skills.practice(avatar, \"survival\", 120)\n"
        "    if res.ok then ccb.services.message(\"练习了生存技能。\") end\n"
        "end",
        "local ccb = require(\"ccb\")\n"
        "-- Fetch and validate the active avatar handle\n"
        "local avatar = ccb.services.handles.avatar()\n"
        "if avatar and avatar:is_valid() then\n"
        "    -- Grant 120 practice points to survival and check res.ok\n"
        "    local res = ccb.services.skills.practice(avatar, \"survival\", 120)\n"
        "    if res.ok then ccb.services.message(\"Practiced survival.\") end\n"
        "end",
    ),
    "services-combat": (
        "给主角添加 30 回合的状态效果",
        "Apply a 30-turn status effect to the player",
        "local ccb = require(\"ccb\")\n"
        "local avatar = ccb.services.handles.avatar()\n"
        "if avatar and avatar:is_valid() then\n"
        "    -- 用 time.turns(30) 构造 30 回合时长，挂上兴奋剂（stim）增益效果\n"
        "    ccb.services.effects.add(avatar, \"stim\", ccb.services.time.turns(30))\n"
        "end",
        "local ccb = require(\"ccb\")\n"
        "local avatar = ccb.services.handles.avatar()\n"
        "if avatar and avatar:is_valid() then\n"
        "    -- Build a 30-turn duration and apply the 'stim' status effect\n"
        "    ccb.services.effects.add(avatar, \"stim\", ccb.services.time.turns(30))\n"
        "end",
    ),
    "services-items": (
        "看看主角手上拿着什么物品",
        "Check what item the player is currently wielding",
        "local ccb = require(\"ccb\")\n"
        "local avatar = ccb.services.handles.avatar()\n"
        "if avatar and avatar:is_valid() then\n"
        "    -- 查询当前手持物品句柄；空手时 res.value 为 nil\n"
        "    local res = ccb.services.inventory.wielded(avatar)\n"
        "    if res.ok and res.value then ccb.services.message(\"正在手持物品。\") end\n"
        "end",
        "local ccb = require(\"ccb\")\n"
        "local avatar = ccb.services.handles.avatar()\n"
        "if avatar and avatar:is_valid() then\n"
        "    -- Query the wielded item handle; res.value is nil when empty-handed\n"
        "    local res = ccb.services.inventory.wielded(avatar)\n"
        "    if res.ok and res.value then ccb.services.message(\"Wielding an item.\") end\n"
        "end",
    ),
    "services-world": (
        "在主角脚下刷出 1 瓶净水",
        "Spawn a bottle of clean water at the player's tile",
        "local ccb = require(\"ccb\")\n"
        "local avatar = ccb.services.handles.avatar()\n"
        "if avatar and avatar:is_valid() then\n"
        "    -- 先读取主角所在的局部三维坐标，再在该格生成 1 份净水\n"
        "    local pos = ccb.services.characters.position(avatar)\n"
        "    if pos.ok then ccb.services.world.spawn_item(pos.value, \"water_clean\", 1) end\n"
        "end",
        "local ccb = require(\"ccb\")\n"
        "local avatar = ccb.services.handles.avatar()\n"
        "if avatar and avatar:is_valid() then\n"
        "    -- Read the avatar's local tripoint, then spawn 1 clean water on that tile\n"
        "    local pos = ccb.services.characters.position(avatar)\n"
        "    if pos.ok then ccb.services.world.spawn_item(pos.value, \"water_clean\", 1) end\n"
        "end",
    ),
    "services-npcs": (
        "查询并弹出一个简单的确认对话框",
        "Show a quick yes/no confirmation prompt",
        "local ccb = require(\"ccb\")\n"
        "-- 弹出支持回放与联机同步的确认框，玩家点确认时 res.value 为 true\n"
        "local res = ccb.services.interaction.confirm(\"要领取补给吗？\")\n"
        "if res.ok and res.value then\n"
        "    ccb.services.message(\"你选择了确认。\")\n"
        "end",
        "local ccb = require(\"ccb\")\n"
        "-- Open a replay-safe confirmation dialog; res.value is true when confirmed\n"
        "local res = ccb.services.interaction.confirm(\"Claim the supply pack?\")\n"
        "if res.ok and res.value then\n"
        "    ccb.services.message(\"Confirmed.\")\n"
        "end",
    ),
    "services-utility": (
        "生成安全的确定性随机整数并输出提示",
        "Roll a deterministic random number and show a message",
        "local ccb = require(\"ccb\")\n"
        "-- 使用引擎确定性随机数掷 1~6（切勿用 math.random，以免破坏回放一致性）\n"
        "local res = ccb.services.random.int(1, 6)\n"
        "if res.ok then\n"
        "    ccb.services.message(\"掷出了：\" .. tostring(res.value))\n"
        "end",
        "local ccb = require(\"ccb\")\n"
        "-- Roll 1..6 via deterministic RNG (avoid math.random so replays stay in sync)\n"
        "local res = ccb.services.random.int(1, 6)\n"
        "if res.ok then\n"
        "    ccb.services.message(\"Rolled: \" .. tostring(res.value))\n"
        "end",
    ),
}

CONTENT_GROUP_EXAMPLES: dict[str, tuple[str, str, str, str]] = {
    "constructors": (
        "在 `main.lua` 里调用首字母大写构建器，最后交给 `ccb.content.add(...)` 生效：",
        "Call a capitalized builder in `main.lua`, chain methods, then pass it to "
        "`ccb.content.add(...)`:",
        "local ccb = require(\"ccb\")\n"
        "-- 创建物品构建器，使用 content.text 标记可翻译名称\n"
        "local charm = ccb.content.Item {\n"
        "    id = \"my_charm\",\n"
        "    name = ccb.content.text(\"purification tag\"),\n"
        "    symbol = \"*\",\n"
        "}\n"
        "-- 重量单位为克（50 克），最后调用 content.add 提交到当前 Mod 事务\n"
        "charm:mass_grams(50)\n"
        "ccb.content.add(charm)",
        "local ccb = require(\"ccb\")\n"
        "-- Create an item builder and wrap its display name for localization\n"
        "local charm = ccb.content.Item {\n"
        "    id = \"my_charm\",\n"
        "    name = ccb.content.text(\"purification tag\"),\n"
        "    symbol = \"*\",\n"
        "}\n"
        "-- Set mass in grams (50 g), then stage it into the current mod transaction\n"
        "charm:mass_grams(50)\n"
        "ccb.content.add(charm)",
    ),
    "define": (
        "在 `*.data.lua` 静态配置文件里直接调用 `define_*`，无需再调用 `add(...)`：",
        "Call `define_*` directly inside `*.data.lua` static data files (no `add(...)` needed):",
        "local ccb = require(\"ccb\")\n"
        "-- define_* 会直接把静态配置表登记进内容库，适合批量写在 .data.lua 中\n"
        "ccb.content.define_ascii_art {\n"
        "    id = \"my_badge\",\n"
        "    lines = { \"<color_c_light_blue>[CCB]</color>\" },\n"
        "}",
        "local ccb = require(\"ccb\")\n"
        "-- define_* registers a static table directly in .data.lua without add(...)\n"
        "ccb.content.define_ascii_art {\n"
        "    id = \"my_badge\",\n"
        "    lines = { \"<color_c_light_blue>[CCB]</color>\" },\n"
        "}",
    ),
    "edit": (
        "用 `edit_*` 打开已有条目，只改动你想修改的字段：",
        "Use `edit_*` to tweak specific fields of an existing definition:",
        "local ccb = require(\"ccb\")\n"
        "-- 打开原版净水（water_clean），仅把价格改为 250 美分（2.50 美元），其余属性保留\n"
        "local patch = ccb.content.edit_item(\"water_clean\")\n"
        "patch:price_cents(250)\n"
        "ccb.content.edit(patch)",
        "local ccb = require(\"ccb\")\n"
        "-- Patch vanilla water_clean: change price to 250 cents ($2.50), keep other fields\n"
        "local patch = ccb.content.edit_item(\"water_clean\")\n"
        "patch:price_cents(250)\n"
        "ccb.content.edit(patch)",
    ),
    "upsert": (
        "用 `upsert_*` 声明条目：已有同名 ID 就更新，没有就新建一份：",
        "Use `upsert_*` to update an entry if its ID exists, or create a new one:",
        "local ccb = require(\"ccb\")\n"
        "-- 若 my_group 已由前置 Mod 定义则原地更新，否则自动新建该建造分组\n"
        "local cg = ccb.content.upsert_construction_group(\"my_group\")\n"
        "cg:name(ccb.content.text(\"Purifier Assembly\"))\n"
        "ccb.content.upsert(cg)",
        "local ccb = require(\"ccb\")\n"
        "-- Update 'my_group' if another mod defined it, or create it fresh\n"
        "local cg = ccb.content.upsert_construction_group(\"my_group\")\n"
        "cg:name(ccb.content.text(\"Purifier Assembly\"))\n"
        "ccb.content.upsert(cg)",
    ),
}

SERVICE_API_TO_SLUG: dict[str, str] = {
    "CcbAchievementsApi": "services-characters",
    "CcbPlatformAchievementsApi": "services-characters",
    "CcbPlatformActivitiesApi": "services-characters",
    "CcbAddictionsApi": "services-characters",
    "CcbBionicsApi": "services-characters",
    "CcbPlatformBionicsApi": "services-characters",
    "CcbCharactersApi": "services-characters",
    "CcbMoraleApi": "services-characters",
    "CcbPlatformMoraleApi": "services-characters",
    "CcbMutationsApi": "services-characters",
    "CcbNeedsApi": "services-characters",
    "CcbProficienciesApi": "services-characters",
    "CcbPlatformProgressionApi": "services-characters",
    "CcbSkillsApi": "services-characters",
    "CcbStatisticsApi": "services-characters",
    "CcbVitaminsApi": "services-characters",
    "CcbPlatformWoundsApi": "services-characters",
    "CcbCreaturesApi": "services-combat",
    "CcbEffectsApi": "services-combat",
    "CcbHordesApi": "services-combat",
    "CcbMartialArtsApi": "services-combat",
    "CcbPlatformMartialArtsApi": "services-combat",
    "CcbMonstersApi": "services-combat",
    "CcbSpawnsApi": "services-combat",
    "CcbSpellsApi": "services-combat",
    "CcbTargetingApi": "services-combat",
    "CcbCraftingApi": "services-items",
    "CcbEquipmentApi": "services-items",
    "CcbInventoryApi": "services-items",
    "CcbPlatformInventoryApi": "services-items",
    "CcbItemCategoriesApi": "services-items",
    "CcbItemsApi": "services-items",
    "CcbRecipesApi": "services-items",
    "CcbPlatformRecipesApi": "services-items",
    "CcbRequirementsApi": "services-items",
    "CcbTradeApi": "services-items",
    "CcbCoordsApi": "services-world",
    "CcbEnvironmentModelsApi": "services-world",
    "CcbMapApi": "services-world",
    "CcbMapgenApi": "services-world",
    "CcbOvermapApi": "services-world",
    "CcbRelocationApi": "services-world",
    "CcbSpaceApi": "services-world",
    "CcbVehiclesApi": "services-world",
    "CcbWeatherApi": "services-world",
    "CcbWorldApi": "services-world",
    "CcbZonesApi": "services-world",
    "CcbCampsApi": "services-npcs",
    "CcbCampExpansionsApi": "services-npcs",
    "CcbCampFoodApi": "services-npcs",
    "CcbCampInventoryApi": "services-npcs",
    "CcbCampResourcesApi": "services-npcs",
    "CcbCampTasksApi": "services-npcs",
    "CcbFactionsApi": "services-npcs",
    "CcbFollowersApi": "services-npcs",
    "CcbPlatformInteractionApi": "services-npcs",
    "CcbPlatformLoreApi": "services-npcs",
    "CcbMissionsApi": "services-npcs",
    "CcbNpcsApi": "services-npcs",
    "CcbNpcGroomingApi": "services-npcs",
    "CcbNpcMedicalApi": "services-npcs",
    "CcbNpcMissionsApi": "services-npcs",
    "CcbNpcOrdersApi": "services-npcs",
    "CcbNpcTrainingApi": "services-npcs",
    "CcbPlatformSnippetsApi": "services-npcs",
    "CcbPlatformTextApi": "services-npcs",
    "CcbConstantsApi": "services-utility",
    "CcbEnumsApi": "services-utility",
    "CcbPlatformGameplayApi": "services-utility",
    "CcbPlatformGameplayOptionsApi": "services-utility",
    "CcbPlatformMessagesApi": "services-utility",
    "CcbModsApi": "services-utility",
    "CcbOptionsApi": "services-utility",
    "CcbRandomApi": "services-utility",
    "CcbPlatformRandomApi": "services-utility",
    "CcbRegistryApi": "services-utility",
    "CcbRegistryDefinitionsApi": "services-utility",
    "CcbSafetyApi": "services-utility",
    "CcbSerdeApi": "services-utility",
    "CcbPlatformSoundApi": "services-utility",
    "CcbPlatformTilesetApi": "services-utility",
    "CcbTimeApi": "services-utility",
    "CcbTypesApi": "services-utility",
    "CcbUnitsApi": "services-utility",
    "CcbVariablesApi": "services-utility",
}

SERVICE_HELPER_PREFIX_ROUTES: tuple[tuple[str, tuple[str, ...]], ...] = (
    (
        "services-npcs",
        (
            "Camp", "CcbCamp", "CcbFaction", "CcbMission", "MissionToken",
            "CcbNpc", "CcbOfferedSkills", "CcbPlatformInteraction", "CcbSellingOffer",
        ),
    ),
    (
        "services-items",
        (
            "CcbBoundedItem", "CcbCrafting", "CcbEquipment", "CcbInventory",
            "CcbItem", "CcbPickupAt", "CcbPlatformRecipe", "CcbRecipe",
            "CcbRequirement", "CcbTrade", "TradeQuoteToken",
        ),
    ),
    (
        "services-combat",
        (
            "CcbCreature", "CcbDamage", "CcbEffect", "CcbFakeSpell",
            "CcbHallucination", "CcbHorde", "HordeEntityToken", "LegacyHordeToken",
            "CcbMartialArt", "CcbMonster", "CcbNearbyMonster", "CcbSpell",
            "CcbTechnique", "CcbVisibleMonster",
        ),
    ),
    (
        "services-world",
        (
            "CcbAvatarTeleport", "CcbColorGrading", "CcbEnvironmentModel",
            "CcbIonosphere", "CcbMap", "CcbNearEarthOrbit", "CcbOvermap",
            "CcbPlatformFieldArea", "CcbPlatformMapgen", "CcbRelocation",
            "CcbSpace", "CcbTroposphere", "CcbVehicle", "CcbWeather",
            "CcbWorld", "CcbZone",
        ),
    ),
    (
        "services-characters",
        (
            "CcbAchievement", "CcbAddiction", "CcbBionic", "CcbBodyPart",
            "CcbCharacter", "CcbHealing", "CcbHealthDeltas", "CcbMorale",
            "CcbMovementModes", "CcbMutation", "CcbNeeds", "CcbPlatformActivity",
            "CcbPlatformBeforInstallsCbm", "CcbPlatformBionic",
            "CcbPlatformCharacter", "CcbPlatformMorale", "CcbPlatformWound",
            "CcbProficiency", "CcbProgression", "CcbSkill", "CcbStatistics",
            "CcbThermalSnapshot", "CcbTimedActivity", "CcbVitamin",
        ),
    ),
)

VOLUME_ORDER = (
    "entrypoint-and-core",
    "services",
    "services-characters",
    "services-combat",
    "services-items",
    "services-world",
    "services-npcs",
    "services-utility",
    "state-tasks-presentation",
    "dialogue",
    "content",
    "runtime-and-events",
    "class-index",
)

SERVICE_CATEGORY_DEFS: list[tuple[str, str, tuple[str, ...]]] = [
    (zh_label, en_label, members)
    for _, zh_label, en_label, members in SERVICE_TOPIC_GROUPS
]

STATIC_CATEGORY_DEFS: list[tuple[str, str, Any]] = [
    ("Static* 静态定义子表", "Static* Static Definition Tables",
     lambda n: n.startswith("Static")),
    ("Item* 物品子选项", "Item* Item Sub-options", lambda n: n.startswith("Item")),
    ("Vehicle* 载具与部件", "Vehicle* Vehicles & Parts", lambda n: n.startswith("Vehicle")),
    ("Recipe* 配方选项", "Recipe* Recipe Options", lambda n: n.startswith("Recipe")),
    ("Ammo* 弹药选项", "Ammo* Ammo Options", lambda n: n.startswith("Ammo")),
    ("Effect* 效果选项", "Effect* Effect Options", lambda n: n.startswith("Effect")),
    ("Map* / Overmap* / Region* 地图与区域", "Map* / Overmap* / Region* Worldgen",
     lambda n: n.startswith(("Map", "Overmap", "Region", "Terrain", "Tile", "UpdateMapgen"))),
    ("Monster* / Npc* 实体选项", "Monster* / Npc* Entity Options",
     lambda n: n.startswith(("Monster", "Npc"))),
    ("Weather* / Climate* / Emission* 环境", "Weather* / Climate* / Emission* Environment",
     lambda n: n.startswith(("Weather", "Climate", "Emission"))),
    ("Platform* 平台辅助结构", "Platform* Platform Helpers",
     lambda n: n.startswith("Platform")),
]

HOOKS_TEXT = {
    "zh_CN": {
        "title": "游戏事件列表",
        "overview_heading": "这里能做什么",
        "overview_body": (
            "用 `require(\"ccb_hooks\")` 可以定义你自己的游戏事件钩子，让其他 Mod 覆盖或包一层逻辑，"
            "也可以等所有 Mod 加载完毕后安全地按顺序调用。最大嵌套深度为 "
            "`MAX_HOOK_DEPTH = {max_depth}`。\n\n"
            "> 进阶规则和魔法公式写法见 [钩子进阶与工具库](reference/native-hooks.md)；"
            "手把手教程见 [监听游戏事件](../../../mods/native-hooks-and-events.md)。"
        ),
        "intro": (
            "查所有可监听的游戏事件名（`ccb.runtime.hook`）、跨 Mod 扩展钩子 "
            "(`require(\"ccb_hooks\")`) 以及内置 `std.*` 工具函数，都在这一页。"
        ),
        "prefix_heading": "官方 Mod 的钩子前缀表",
        "prefix_headers": ("小写 Mod ID", "钩子前缀"),
        "prefix_intro": (
            "钩子 ID 的格式是 `前缀:分组.名称`（例如 `my_mod:sample.greet`）；"
            "不在下表里的 Mod 默认直接用小写后的 Mod ID 当作前缀。"
        ),
        "schema_heading": "参数类型检查表支持的名称",
        "schema_intro": (
            "提取自 `data/lua/ccb_hooks.lua` 的参数类型检查表；"
            "末尾加 `?` 表示可选，用 `|` 表示多种类型都可以。"
        ),
        "classes_heading": "`ccb_hooks` 选项表与类型",
        "functions_heading": "`ccb_hooks.*` 常用函数",
        "engine_hooks_heading": "引擎自带的游戏事件钩子 (`ccb.runtime.hook`)",
        "engine_hooks_intro": (
            "下面列出了引擎里全部可监听的事件。`observe` 只通知你发生了什么，不会改结果；"
            "`intercept` 允许你返回指定的字段，用来拦下或改写引擎默认行为。"
        ),
        "engine_headers": ("事件钩子名", "模式", "什么时候触发", "传入参数", "可返回的字段"),
        "payload_heading": "相关事件参数类型索引",
        "payload_intro": (
            "下面这些类型定义在 `ccb_platform_v1.d.lua`，点击直接跳转到对应分卷查看字段。"
        ),
        "payload_headers": ("类型名称", "所属分卷", "字段数", "源码行"),
        "std_heading": "内置 Lua 小工具模块 (`data/lua/std/*`)",
        "std_headers": ("模块", "用途", "源码路径", "导出函数"),
        "observe": "observe（只观察）",
        "intercept": "intercept（可拦截改写）",
        "none": "—",
        "no_args": "无需参数",
        "no_ret_fields": "只观察，无返回值",
    },
    "en": {
        "title": "Game Events & Hooks",
        "overview_heading": "What you can do here",
        "overview_body": (
            "Use `require(\"ccb_hooks\")` to define your own game event hooks so other Mods "
            "can override or wrap your logic, and call them safely once every Mod finishes "
            "loading. Maximum nesting depth is `MAX_HOOK_DEPTH = {max_depth}`.\n\n"
            "> For deeper rules and magic formula handlers, see "
            "[Hooks & Std Modules](reference/native-hooks.md). "
            "For a hands-on walkthrough, see "
            "[Events & Hooks](../../../mods/native-hooks-and-events.md)."
        ),
        "intro": (
            "Look up every built-in game event you can hook (`ccb.runtime.hook`), "
            "cross-Mod hook helpers (`require(\"ccb_hooks\")`), and the built-in `std.*` "
            "utility modules."
        ),
        "prefix_heading": "Official Mod Hook Prefix Map",
        "prefix_headers": ("Lowercased Mod ID", "Hook Prefix"),
        "prefix_intro": (
            "Hook IDs follow `prefix:group.name` (for example `my_mod:sample.greet`). "
            "Mods not listed below simply use their lowercased Mod ID as the prefix."
        ),
        "schema_heading": "Allowed Parameter Type Names",
        "schema_intro": (
            "Extracted from the parameter check table in `data/lua/ccb_hooks.lua`. "
            "Add `?` to make a field optional, or use `|` to allow more than one type."
        ),
        "classes_heading": "`ccb_hooks` Option Tables & Types",
        "functions_heading": "`ccb_hooks.*` Functions",
        "engine_hooks_heading": "Built-in Engine Event Hooks (`ccb.runtime.hook`)",
        "engine_hooks_intro": (
            "Every engine event you can attach a handler to. `observe` events only notify you; "
            "`intercept` events let you return the listed fields to block or change the result."
        ),
        "engine_headers": ("Hook Name", "Mode", "When it fires", "Arguments", "Return Fields"),
        "payload_heading": "Related Event Data Types",
        "payload_intro": (
            "These types live in `ccb_platform_v1.d.lua`; click any link to inspect its fields."
        ),
        "payload_headers": ("Type Name", "Volume", "Fields", "Source Line"),
        "std_heading": "Built-in Lua Utility Modules (`data/lua/std/*`)",
        "std_headers": ("Module", "What it does", "Source Path", "Exported Functions"),
        "observe": "observe (read-only)",
        "intercept": "intercept (can modify)",
        "none": "—",
        "no_args": "none",
        "no_ret_fields": "read-only (none)",
    },
}


class LuaReferenceError(ValueError):
    """Lua Platform v1 contract or declarations are invalid or inconsistent."""


@dataclass(frozen=True)
class AliasDecl:
    name: str
    definition: str
    doc: str
    line: int


@dataclass(frozen=True)
class FieldDecl:
    name: str
    optional: bool
    type_str: str
    desc: str
    doc: str
    line: int


@dataclass(frozen=True)
class OperatorDecl:
    signature: str
    line: int


@dataclass
class ClassDecl:
    name: str
    bases: list[str]
    doc: str
    line: int
    fields: list[FieldDecl] = field(default_factory=list)
    operators: list[OperatorDecl] = field(default_factory=list)


@dataclass(frozen=True)
class ParamDecl:
    name: str
    optional: bool
    type_str: str
    desc: str


@dataclass(frozen=True)
class ReturnDecl:
    type_str: str
    rest: str


@dataclass(frozen=True)
class FunctionDecl:
    owner: str
    call_sep: str
    name: str
    raw_params: str
    params: list[ParamDecl]
    returns: list[ReturnDecl]
    doc: str
    line: int


@dataclass(frozen=True)
class ParsedDeclarations:
    aliases: dict[str, AliasDecl]
    classes: dict[str, ClassDecl]
    functions: list[FunctionDecl]


@dataclass(frozen=True)
class EngineHookSpec:
    name: str
    mode: str
    args: list[str]
    result_fields: list[str]


@dataclass(frozen=True)
class StdModuleSpec:
    module_name: str
    source_path: str
    functions: list[str]


@dataclass(frozen=True)
class HooksContract:
    parsed: ParsedDeclarations
    param_types: list[str]
    prefix_map: list[tuple[str, str]]
    max_depth: int
    engine_hooks: list[EngineHookSpec]
    std_modules: list[StdModuleSpec]


def run_git(repository: Path, *args: str) -> bytes:
    """Run a read-only git command in the source repository."""
    result = subprocess.run(
        ["git", "-C", str(repository), *args],
        check=False,
        capture_output=True,
    )
    if result.returncode:
        message = result.stderr.decode("utf-8", errors="replace").strip()
        raise LuaReferenceError(message or f"git {' '.join(args)} failed")
    return result.stdout


def git_show(repository: Path, commit: str, path: str) -> bytes:
    """Read an exact file blob from git at ``commit:path``."""
    return run_git(repository, "show", f"{commit}:{path}")


def git_show_optional(repository: Path, commit: str, path: str | None) -> str | None:
    """Return UTF-8 text from ``commit:path`` or ``None`` if absent."""
    if not path:
        return None
    result = subprocess.run(
        ["git", "-C", str(repository), "show", f"{commit}:{path}"],
        check=False,
        capture_output=True,
    )
    if result.returncode != 0:
        return None
    return result.stdout.decode("utf-8")


ENGINE_HOOK_SPEC_RE = re.compile(
    r'\{\s*"(on_[a-z0-9_]+)"\s*,\s*script_hook_mode::(observe|intercept)\s*,'
    r'\s*\{([^}]*)\}(?:\s*,\s*\{([^}]*)\})?\s*\}',
    re.S,
)
STD_FUNC_RE = re.compile(r"^function\s+([A-Za-z0-9_.:]+)\(([^)]*)\)", re.M)


def parse_hook_param_types(lua_text: str) -> list[str]:
    """Extract supported param schema tokens from data/lua/ccb_hooks.lua."""
    block = re.search(r"local TYPE_CHECKS\s*=\s*\{(.*?)\n\}", lua_text, re.S)
    if not block:
        return []
    matches = re.findall(
        r'^\s*(?:\["([^"]+)"\]|([A-Za-z_][A-Za-z0-9_]*))\s*=',
        block.group(1),
        re.M,
    )
    return [a or b for a, b in matches]


def parse_prefix_map(cpp_text: str) -> list[tuple[str, str]]:
    """Extract official mod_id -> hook prefix overrides from hook_registry.cpp."""
    block = re.search(
        r"HookRegistry::normalize_prefix\(.*?\)\s*\{(.*?)\n\}",
        cpp_text,
        re.S,
    )
    if not block:
        return []
    return re.findall(
        r'if\(\s*lower\s*==\s*"([^"]+)"\s*\)\s*\{\s*return\s*"([^"]+)";',
        block.group(1),
    )


def parse_max_hook_depth(header_text: str) -> int:
    """Extract max_hook_depth constant from hook_registry.h."""
    match = re.search(r"max_hook_depth\s*=\s*(\d+)", header_text)
    return int(match.group(1)) if match else 64


def parse_engine_hook_specs(cpp_text: str) -> list[EngineHookSpec]:
    """Extract script_hook_specs() entries from hook_specs.cpp."""
    specs: list[EngineHookSpec] = []
    for name, mode, args_raw, res_raw in ENGINE_HOOK_SPEC_RE.findall(cpp_text):
        args = [tok.strip().strip('"') for tok in args_raw.split(",") if tok.strip()]
        res = [tok.strip().strip('"') for tok in res_raw.split(",") if tok.strip()]
        specs.append(EngineHookSpec(name=name, mode=mode, args=args, result_fields=res))
    specs.sort(key=lambda s: s.name)
    return specs


def parse_std_module(source_path: str, lua_text: str) -> StdModuleSpec:
    """Extract exported M.<fn>(...) signatures from a data/lua/std/*.lua module."""
    stem = Path(source_path).stem
    funcs = [
        f"{name.removeprefix('M.')}({params.strip()})"
        for name, params in STD_FUNC_RE.findall(lua_text)
    ]
    return StdModuleSpec(module_name=f"std.{stem}", source_path=source_path, functions=funcs)


def load_hooks_contract(
    repository: Path,
    commit: str,
    config: dict[str, Any],
) -> HooksContract | None:
    """Load ccb_hooks.d.lua and optional engine hook sources at ``commit``."""
    hooks_decl_path = config.get("hooks_declarations_path")
    if not hooks_decl_path:
        return None
    hooks_decl_text = git_show_optional(repository, commit, hooks_decl_path)
    if hooks_decl_text is None:
        return None
    parsed = parse_declarations(hooks_decl_text)

    hooks_lua = git_show_optional(repository, commit, config.get("hooks_source_path"))
    param_types = parse_hook_param_types(hooks_lua) if hooks_lua else []

    reg_cpp = git_show_optional(repository, commit, config.get("hooks_registry_path"))
    prefix_map = parse_prefix_map(reg_cpp) if reg_cpp else []

    reg_hdr = git_show_optional(repository, commit, config.get("hooks_registry_header_path"))
    max_depth = parse_max_hook_depth(reg_hdr) if reg_hdr else 64

    specs_cpp = git_show_optional(repository, commit, config.get("hooks_specs_path"))
    engine_hooks = parse_engine_hook_specs(specs_cpp) if specs_cpp else []

    std_modules: list[StdModuleSpec] = []
    for std_path in config.get("hooks_std_paths", []):
        std_text = git_show_optional(repository, commit, std_path)
        if std_text is not None:
            std_modules.append(parse_std_module(std_path, std_text))

    return HooksContract(
        parsed=parsed,
        param_types=param_types,
        prefix_map=prefix_map,
        max_depth=max_depth,
        engine_hooks=engine_hooks,
        std_modules=std_modules,
    )


def load_config(path: Path = CONFIG_PATH) -> dict[str, Any]:
    """Load and validate config/lua-platform-v1-reference.yml."""
    if not path.is_file():
        raise LuaReferenceError(f"missing config file: {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise LuaReferenceError(f"{path} must use schema_version: 1")
    commit = data.get("source_commit")
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise LuaReferenceError(f"{path}: source_commit must be a 40-char lowercase SHA")
    volumes = data.get("volumes")
    if not isinstance(volumes, list) or len(volumes) < 7:
        raise LuaReferenceError(f"{path}: volumes must list at least 7 reference volumes")
    return data


def resolve_commit(repository: Path | None, config: dict[str, Any], override: str | None) -> str:
    """Resolve pinned or overridden commit to a full 40-char SHA."""
    target = override or config["source_commit"]
    if repository is None:
        if not re.fullmatch(r"[0-9a-f]{40}", target):
            raise LuaReferenceError("--source-repo is required to resolve non-SHA ref")
        return target
    resolved = run_git(repository, "rev-parse", f"{target}^{{commit}}").decode("utf-8").strip()
    if not re.fullmatch(r"[0-9a-f]{40}", resolved):
        raise LuaReferenceError(f"resolved invalid commit SHA: {resolved}")
    return resolved


def split_type_and_rest(text: str) -> tuple[str, str]:
    """Split a LuaLS type expression from trailing prose using balanced delimiters."""
    s = text.strip()
    if not s:
        return "", ""
    paren = angle = brace = bracket = 0
    quote: str | None = None
    i = 0
    n = len(s)
    expect_ret = False
    while i < n:
        ch = s[i]
        if quote is not None:
            if ch == "\\" and i + 1 < n:
                i += 2
                continue
            if ch == quote:
                quote = None
            i += 1
            continue
        if ch in ("'", '"'):
            quote = ch
            i += 1
            continue
        if ch == "(":
            paren += 1
        elif ch == ")":
            paren = max(0, paren - 1)
            if paren == 0 and angle == 0 and brace == 0 and bracket == 0:
                if i + 1 < n and s[i + 1] == ":":
                    expect_ret = True
        elif ch == "<":
            angle += 1
        elif ch == ">":
            angle = max(0, angle - 1)
        elif ch == "{":
            brace += 1
        elif ch == "}":
            brace = max(0, brace - 1)
        elif ch == "[":
            bracket += 1
        elif ch == "]":
            bracket = max(0, bracket - 1)
        elif ch.isspace() and paren == 0 and angle == 0 and brace == 0 and bracket == 0:
            j = i
            while j < n and s[j].isspace():
                j += 1
            prev_char = s[i - 1] if i > 0 else ""
            next_char = s[j] if j < n else ""
            if expect_ret:
                expect_ret = False
                i = j
                continue
            if prev_char in ("|", "&", ",", ":") or next_char in ("|", "&"):
                i = j
                continue
            return s[:i], s[j:].strip()
        if expect_ret and ch != ")" and not ch.isspace() and ch != ":":
            expect_ret = False
        i += 1
    return s, ""


def parse_declarations(text: str) -> ParsedDeclarations:
    """Parse LuaLS classes, fields, operators, aliases, and functions from .d.lua."""
    aliases: dict[str, AliasDecl] = {}
    classes: dict[str, ClassDecl] = {}
    functions: list[FunctionDecl] = []

    pending_docs: list[str] = []
    pending_params: list[ParamDecl] = []
    pending_returns: list[ReturnDecl] = []
    current_class: ClassDecl | None = None
    active_alias_name: str | None = None
    active_alias_parts: list[str] = []
    active_alias_doc = ""
    active_alias_line = 0

    def flush_alias() -> None:
        nonlocal active_alias_name, active_alias_parts, active_alias_doc, active_alias_line
        if active_alias_name is None:
            return
        parts = [part.strip() for part in active_alias_parts if part.strip()]
        definition = ""
        for part in parts:
            if not definition:
                definition = part
            elif definition.endswith("|") or part.startswith("|"):
                definition = f"{definition} {part}"
            else:
                definition = f"{definition} | {part}"
        aliases[active_alias_name] = AliasDecl(
            name=active_alias_name,
            definition=definition,
            doc=active_alias_doc,
            line=active_alias_line,
        )
        active_alias_name = None
        active_alias_parts = []
        active_alias_doc = ""
        active_alias_line = 0

    for lineno, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            flush_alias()
            pending_docs.clear()
            pending_params.clear()
            pending_returns.clear()
            continue

        if line.startswith("---|"):
            if active_alias_name is not None:
                active_alias_parts.append(line[4:].strip())
            continue

        if active_alias_name is not None:
            flush_alias()

        if line.startswith("---@meta"):
            pending_docs.clear()
            continue

        if line.startswith("---@alias "):
            match = ALIAS_RE.match(line)
            if not match:
                raise LuaReferenceError(f"d.lua:{lineno}: invalid @alias declaration: {line}")
            active_alias_name = match.group(1)
            first_part = (match.group(2) or "").strip()
            active_alias_parts = [first_part] if first_part else []
            active_alias_doc = " ".join(pending_docs).strip()
            active_alias_line = lineno
            pending_docs.clear()
            current_class = None
            continue

        if line.startswith("---@class "):
            match = CLASS_RE.match(line)
            if not match:
                raise LuaReferenceError(f"d.lua:{lineno}: invalid @class declaration: {line}")
            cname = match.group(1)
            bases = (
                [b.strip() for b in match.group(2).split(",") if b.strip()]
                if match.group(2)
                else []
            )
            decl = ClassDecl(
                name=cname,
                bases=bases,
                doc=" ".join(pending_docs).strip(),
                line=lineno,
            )
            classes[cname] = decl
            current_class = decl
            pending_docs.clear()
            pending_params.clear()
            pending_returns.clear()
            continue

        if line.startswith("---@field "):
            if current_class is None:
                raise LuaReferenceError(f"d.lua:{lineno}: @field outside @class: {line}")
            match = FIELD_RE.match(line)
            if not match:
                raise LuaReferenceError(f"d.lua:{lineno}: invalid @field: {line}")
            raw_name = match.group(1)
            optional = raw_name.endswith("?")
            fname = raw_name[:-1] if optional else raw_name
            type_str, desc = split_type_and_rest(match.group(2))
            current_class.fields.append(
                FieldDecl(
                    name=fname,
                    optional=optional,
                    type_str=type_str or "any",
                    desc=desc,
                    doc=" ".join(pending_docs).strip(),
                    line=lineno,
                )
            )
            pending_docs.clear()
            continue

        if line.startswith("---@operator "):
            if current_class is None:
                raise LuaReferenceError(f"d.lua:{lineno}: @operator outside @class: {line}")
            match = OPERATOR_RE.match(line)
            if match:
                current_class.operators.append(OperatorDecl(match.group(1).strip(), lineno))
            pending_docs.clear()
            continue

        if line.startswith("---@param "):
            match = PARAM_RE.match(line)
            if not match:
                raise LuaReferenceError(f"d.lua:{lineno}: invalid @param: {line}")
            raw_name = match.group(1)
            optional = raw_name.endswith("?")
            pname = raw_name[:-1] if optional else raw_name
            type_str, desc = split_type_and_rest(match.group(2))
            pending_params.append(
                ParamDecl(
                    name=pname,
                    optional=optional,
                    type_str=type_str or "any",
                    desc=desc,
                )
            )
            continue

        if line.startswith("---@return "):
            match = RETURN_RE.match(line)
            if not match:
                raise LuaReferenceError(f"d.lua:{lineno}: invalid @return: {line}")
            type_str, rest = split_type_and_rest(match.group(1))
            pending_returns.append(ReturnDecl(type_str=type_str or "any", rest=rest))
            continue

        if line.startswith("---"):
            doc_line = line[3:].strip()
            if doc_line:
                pending_docs.append(doc_line)
            continue

        if line.startswith("--"):
            continue

        fmatch = FUNC_RE.match(line)
        if fmatch:
            functions.append(
                FunctionDecl(
                    owner=fmatch.group(1),
                    call_sep=fmatch.group(2),
                    name=fmatch.group(3),
                    raw_params=fmatch.group(4).strip(),
                    params=list(pending_params),
                    returns=list(pending_returns),
                    doc=" ".join(pending_docs).strip(),
                    line=lineno,
                )
            )
            pending_docs.clear()
            pending_params.clear()
            pending_returns.clear()
            continue

        pending_docs.clear()
        pending_params.clear()
        pending_returns.clear()

    flush_alias()
    return ParsedDeclarations(aliases=aliases, classes=classes, functions=functions)


def load_and_validate_contract(
    repository: Path,
    commit: str,
    config: dict[str, Any],
) -> tuple[dict[str, Any], ParsedDeclarations]:
    """Load JSON contract and LuaLS declarations from git and verify parity."""
    contract_raw = git_show(repository, commit, config["api_contract_path"])
    try:
        contract = json.loads(contract_raw)
    except json.JSONDecodeError as error:
        raise LuaReferenceError(f"{config['api_contract_path']}: invalid JSON: {error}") from error
    if not isinstance(contract, dict):
        raise LuaReferenceError("API contract JSON must be an object")

    schema_path = config.get("api_schema_path")
    if schema_path:
        try:
            schema = json.loads(git_show(repository, commit, schema_path))
            jsonschema.Draft202012Validator(schema).validate(contract)
        except (json.JSONDecodeError, jsonschema.ValidationError) as error:
            raise LuaReferenceError(f"API contract failed schema {schema_path}: {error}") from error

    if contract.get("contract_id") != "ccb_platform_api_v1" or contract.get("schema_version") != 1:
        raise LuaReferenceError("unsupported ccb_platform_api_v1 contract version or id")

    lua_luals = contract.get("lua_luals", {})
    classes = lua_luals.get("classes", [])
    functions = lua_luals.get("functions", [])
    if lua_luals.get("class_count") != len(classes):
        raise LuaReferenceError("lua_luals.class_count mismatch")
    if lua_luals.get("function_count") != len(functions):
        raise LuaReferenceError("lua_luals.function_count mismatch")

    decl_raw = git_show(repository, commit, config["declarations_path"]).decode("utf-8")
    parsed = parse_declarations(decl_raw)

    json_class_names = [item["name"] for item in classes]
    if len(json_class_names) != len(set(json_class_names)):
        raise LuaReferenceError("duplicate class names in lua_luals.classes")
    missing_classes = sorted(set(json_class_names) - set(parsed.classes))
    if missing_classes:
        raise LuaReferenceError(
            "classes in JSON missing from .d.lua: " + ", ".join(missing_classes[:10])
        )

    json_func_keys = {(item["owner"], item["name"]) for item in functions}
    if len(json_func_keys) != len(functions):
        raise LuaReferenceError("duplicate (owner, name) functions in lua_luals.functions")
    parsed_func_keys = {(fn.owner, fn.name) for fn in parsed.functions}
    missing_funcs = sorted(json_func_keys - parsed_func_keys)
    if missing_funcs:
        raise LuaReferenceError(
            "functions in JSON missing from .d.lua: "
            + ", ".join(f"{o}.{n}" for o, n in missing_funcs[:10])
        )
    return contract, parsed


def classify_service_class(name: str) -> str:
    """Assign a Ccb* or service helper class to one of the 7 services volumes."""
    if name == "CcbPlatformServices":
        return "services"
    if name in SERVICE_API_TO_SLUG:
        return SERVICE_API_TO_SLUG[name]
    for slug, prefixes in SERVICE_HELPER_PREFIX_ROUTES:
        if name.startswith(prefixes):
            return slug
    return "services-utility"


def classify_class(name: str) -> str:
    """Deterministically assign every LuaLS class to one of the 13 volume slugs."""
    if name in CORE_CLASSES:
        return "entrypoint-and-core"
    if name in STATE_TASKS_PRES_CLASSES:
        return "state-tasks-presentation"
    if "Dialogue" in name:
        return "dialogue"
    if (
        name in RUNTIME_EXTRA_CLASSES
        or name == "CcbHooksNative"
        or name.startswith("CcbNativeHook")
        or name.endswith("Hook")
        or name.endswith("Payload")
        or name.startswith("CcbEnchantment")
    ):
        return "runtime-and-events"
    if (
        name in CONTENT_EXTRA_CLASSES
        or name.startswith("Ordered")
        or ((name.endswith("Definition") or name.endswith("DefinitionOptions"))
            and not name.startswith("Ccb"))
    ):
        return "content"
    if name in SERVICE_EXTRA_CLASSES or name.startswith("Ccb"):
        return classify_service_class(name)
    return "class-index"


def partition_contract(
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
) -> tuple[dict[str, list[str]], dict[str, str], dict[str, list[FunctionDecl]]]:
    """Partition all JSON classes and functions across the 7 volumes."""
    json_classes = [item["name"] for item in contract["lua_luals"]["classes"]]
    json_func_set = {(item["owner"], item["name"]) for item in contract["lua_luals"]["functions"]}

    class_volume: dict[str, str] = {}
    volume_classes: dict[str, list[str]] = defaultdict(list)
    for cname in json_classes:
        slug = classify_class(cname)
        class_volume[cname] = slug
        volume_classes[slug].append(cname)

    funcs_by_owner: dict[str, list[FunctionDecl]] = defaultdict(list)
    for fn in parsed.functions:
        if (fn.owner, fn.name) in json_func_set:
            if fn.owner not in class_volume:
                raise LuaReferenceError(f"function {fn.owner}.{fn.name} owner not in classes")
            funcs_by_owner[fn.owner].append(fn)

    for owner in funcs_by_owner:
        funcs_by_owner[owner].sort(key=lambda fn: (fn.name, fn.line))

    ordered_volumes = order_volume_classes(volume_classes, contract)
    covered_classes = sum(len(v) for v in ordered_volumes.values())
    covered_funcs = sum(len(funcs_by_owner.get(c, [])) for v in ordered_volumes.values() for c in v)
    if covered_classes != len(json_classes):
        raise LuaReferenceError(
            f"class coverage mismatch: {covered_classes} != {len(json_classes)}"
        )
    if covered_funcs != len(json_func_set):
        raise LuaReferenceError(
            f"function coverage mismatch: {covered_funcs} != {len(json_func_set)}"
        )
    return ordered_volumes, class_volume, funcs_by_owner


def order_volume_classes(
    volume_classes: dict[str, list[str]],
    contract: dict[str, Any],
) -> dict[str, list[str]]:
    """Order classes ergonomically within each volume (primary APIs first)."""
    priority: dict[str, list[str]] = {
        "entrypoint-and-core": [
            "CcbPlatformV1",
            "ModDefinition",
            "ModDefinitionOptions",
            "CcbResult",
            "CcbPlatformResultError",
            "GameHandle",
            "CcbHandlesApi",
            "GameId",
            "GameEnum",
            "PointCoord",
            "TripointCoord",
            "TimeDuration",
            "TimePoint",
            "UnitValue",
            "LocalizedText",
            "NullValue",
        ],
        "services": ["CcbPlatformServices"],
        "services-characters": [
            "CcbCharactersApi", "CcbNeedsApi", "CcbPlatformWoundsApi",
            "CcbVitaminsApi", "CcbAddictionsApi", "CcbPlatformMoraleApi",
            "CcbSkillsApi", "CcbProficienciesApi", "CcbMutationsApi",
            "CcbPlatformBionicsApi", "CcbPlatformActivitiesApi",
            "CcbPlatformProgressionApi", "CcbPlatformAchievementsApi",
            "CcbStatisticsApi", "CcbAchievementsApi", "CcbBionicsApi",
            "CcbMoraleApi",
        ],
        "services-combat": [
            "CcbCreaturesApi", "CcbMonstersApi", "CcbEffectsApi",
            "CcbSpellsApi", "CcbPlatformMartialArtsApi", "CcbTargetingApi",
            "CcbSpawnsApi", "CcbHordesApi", "CcbMartialArtsApi",
        ],
        "services-items": [
            "CcbItemsApi", "CcbPlatformInventoryApi", "CcbEquipmentApi",
            "CcbCraftingApi", "CcbPlatformRecipesApi", "CcbRequirementsApi",
            "CcbTradeApi", "CcbItemCategoriesApi", "CcbInventoryApi",
            "CcbRecipesApi",
        ],
        "services-world": [
            "CcbWorldApi", "CcbMapApi", "CcbMapgenApi", "CcbOvermapApi",
            "CcbRelocationApi", "CcbVehiclesApi", "CcbWeatherApi",
            "CcbZonesApi", "CcbSpaceApi", "CcbEnvironmentModelsApi",
            "CcbCoordsApi",
        ],
        "services-npcs": [
            "CcbNpcsApi", "CcbNpcOrdersApi", "CcbNpcMissionsApi",
            "CcbNpcMedicalApi", "CcbNpcTrainingApi", "CcbNpcGroomingApi",
            "CcbFactionsApi", "CcbFollowersApi", "CcbCampsApi",
            "CcbCampExpansionsApi", "CcbCampFoodApi", "CcbCampInventoryApi",
            "CcbCampResourcesApi", "CcbCampTasksApi", "CcbMissionsApi",
            "CcbPlatformInteractionApi", "CcbPlatformLoreApi",
            "CcbPlatformSnippetsApi", "CcbPlatformTextApi",
        ],
        "services-utility": [
            "CcbTimeApi", "CcbUnitsApi", "CcbPlatformRandomApi",
            "CcbRandomApi", "CcbConstantsApi", "CcbVariablesApi",
            "CcbEnumsApi", "CcbTypesApi", "CcbRegistryApi",
            "CcbRegistryDefinitionsApi", "CcbSerdeApi", "CcbModsApi",
            "CcbOptionsApi", "CcbSafetyApi", "CcbPlatformMessagesApi",
            "CcbPlatformSoundApi", "CcbPlatformTilesetApi",
            "CcbPlatformGameplayApi", "CcbPlatformGameplayOptionsApi",
        ],
        "content": [
            "CcbPlatformContent", "ItemDefinition", "RecipeDefinition",
            "MonsterDefinition", "EffectTypeDefinition", "SpellDefinition",
            "MutationDefinition", "BionicDefinition", "VehicleDefinition",
            "ConstructionDefinition", "ScriptMapgenContext", "MapgenPatch",
        ],
        "runtime-and-events": ["CcbPlatformRuntime", "CcbPlatformNativeEventsApi"],
        "dialogue": [
            "CcbPlatformDialogueApi",
            "PlatformDialogueContext",
            "StaticDialogueActions",
            "StaticDialoguePredicates",
        ],
        "state-tasks-presentation": [
            "CcbPlatformState",
            "CcbPlatformStateScope",
            "CcbPlatformStateKeyPage",
            "CcbPlatformTasks",
            "PlatformTaskPayload",
            "PlatformTaskMigration",
            "CcbPlatformTaskSnapshot",
            "CcbPlatformTaskPage",
            "CcbPlatformTaskParticipantDescriptor",
            "CcbPlatformPresentation",
            "PlatformCanvasOptions",
            "PlatformCanvasContext",
            "PlatformChoice",
            "PlatformTextInputOptions",
        ],
        "class-index": [],
    }
    ordered: dict[str, list[str]] = {}
    for slug in VOLUME_ORDER:
        items = set(volume_classes.get(slug, []))
        head = [name for name in priority.get(slug, []) if name in items]
        rest = sorted(items - set(head))
        apis = [name for name in rest if name.endswith("Api")]
        helpers = [name for name in rest if not name.endswith("Api")]
        ordered[slug] = head + apis + helpers
    return ordered


def code(value: object) -> str:
    """Format an inline code value safely as HTML <code>."""
    return f"<code>{html.escape(str(value), quote=True)}</code>"


def escape_prose(text: str) -> str:
    """Escape raw angle-bracket generics and Markdown table pipes in docstrings."""
    if not text:
        return ""
    parts = re.split(r"(`[^`]*`)", text.replace("\n", " "))
    out: list[str] = []
    for index, part in enumerate(parts):
        if index % 2 == 1:
            out.append(part.replace("|", "&#124;"))
        else:
            escaped = TAG_RE.sub(lambda m: f"&lt;{m.group(1)}&gt;", part)
            out.append(escaped.replace("|", "&#124;"))
    return " ".join("".join(out).split())


def cell(value: object) -> str:
    """Sanitize a Markdown table cell string."""
    return str(value).replace("|", "&#124;").replace("\n", " ")


def d_lua_link(commit: str, decl_path: str, line: int) -> str:
    """Return a GitHub permalink to a specific line in ccb_platform_v1.d.lua."""
    url = f"{SOURCE_BASE_URL}/{commit}/{decl_path}#L{line}"
    return f"[{code(f'{decl_path}:{line}')}]({url})"


def class_link(cname: str, class_volume: dict[str, str], current_slug: str) -> str:
    """Return a relative Markdown link to a class heading across volumes."""
    target_slug = class_volume.get(cname)
    if not target_slug:
        return code(cname)
    anchor = cname.lower()
    if target_slug == current_slug:
        return f"[{code(cname)}](#{anchor})"
    return f"[{code(cname)}]({target_slug}.md#{anchor})"


def format_param_cell(fn: FunctionDecl, language: str) -> str:
    """Format function parameters concisely for a Markdown table cell."""
    if not fn.params:
        return code(fn.raw_params) if fn.raw_params else TEXT[language]["none"]
    items: list[str] = []
    for param in fn.params:
        opt = "?" if param.optional else ""
        entry = f"{code(param.name + opt)}: {code(param.type_str)}"
        if param.desc:
            entry += f" — {escape_prose(param.desc)}"
        items.append(entry)
    return "<br>".join(items)


def format_return_cell(fn: FunctionDecl, language: str) -> str:
    """Format function return annotations concisely for a Markdown table cell."""
    if not fn.returns:
        return code("nil")
    items: list[str] = []
    for ret in fn.returns:
        entry = code(ret.type_str)
        if ret.rest:
            entry += f" — {escape_prose(ret.rest)}"
        items.append(entry)
    return "<br>".join(items)


def content_method_group(name: str) -> str:
    """Group CcbPlatformContent methods for readable chunking."""
    if name[:1].isupper():
        return "constructors"
    if name.startswith("define_"):
        return "define"
    if name.startswith("edit_"):
        return "edit"
    if name.startswith("upsert_"):
        return "upsert"
    return "other"


def load_yaml_optional(path: Path | None) -> dict[str, Any]:
    """Load an optional YAML mapping file; return an empty dict when absent."""
    if path is None or not path.is_file():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise LuaReferenceError(f"{path}: expected top-level YAML mapping")
    return data


def load_glossary(path: Path | None = GLOSSARY_PATH) -> dict[str, Any]:
    """Load config/lua-api-zh-glossary.yml if present."""
    return load_yaml_optional(path)


def load_snippets(path: Path | None = SNIPPETS_PATH) -> dict[str, dict[str, Any]]:
    """Load verified snippet entries from config/lua-api-snippets.yml."""
    data = load_yaml_optional(path)
    entries = data.get("snippets", {})
    return entries if isinstance(entries, dict) else {}


def split_identifier_words(name: str) -> list[str]:
    """Split snake_case and CamelCase identifiers into lowercase word tokens."""
    cleaned = name.strip("[]?")
    step1 = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", cleaned)
    step2 = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", step1)
    return [tok.lower() for tok in re.split(r"[^A-Za-z0-9]+", step2) if tok]


def humanize_words_zh(name: str) -> str:
    """Convert an identifier into a concise, readable Chinese phrase."""
    tokens = split_identifier_words(name)
    if not tokens:
        return f"`{name}`"
    translated: list[str] = []
    for tok in tokens:
        zh = ENGLISH_TERM_ZH.get(tok)
        if zh:
            if not translated or translated[-1] != zh:
                translated.append(zh)
        elif tok.isdigit():
            translated.append(tok)
        else:
            translated.append(tok)
    phrase = "".join(
        t if re.search(r"[\u4e00-\u9fff]", t) else f" {t} "
        for t in translated
    )
    return " ".join(phrase.split())


def humanize_words_en(name: str) -> str:
    """Convert an identifier into a readable English phrase."""
    tokens = split_identifier_words(name)
    return " ".join(tokens) if tokens else name


def link_type_expr(
    type_str: str,
    class_volume: dict[str, str],
    current_slug: str,
) -> str:
    """Wrap known LuaLS class identifiers in clickable links inside a type string."""
    raw = type_str.strip()
    if raw in class_volume:
        return class_link(raw, class_volume, current_slug)
    return code(raw)


def _phrase_zh(name: str) -> str:
    """Convert an identifier to natural Chinese, falling back to backticked name."""
    tokens = split_identifier_words(name)
    if not tokens:
        return f"`{name}`"
    translated: list[str] = []
    for tok in tokens:
        zh = ENGLISH_TERM_ZH.get(tok)
        if zh:
            if not translated or translated[-1] != zh:
                translated.append(zh)
        elif tok.isdigit():
            translated.append(tok)
        else:
            translated.append(tok)
    has_zh = any(re.search(r"[\u4e00-\u9fff]", t) for t in translated)
    if not has_zh:
        return f"`{name}`"
    parts: list[str] = []
    for i, t in enumerate(translated):
        is_zh = bool(re.search(r"[\u4e00-\u9fff]", t))
        if i > 0:
            prev_zh = bool(re.search(r"[\u4e00-\u9fff]", translated[i - 1]))
            if is_zh != prev_zh or (not is_zh and not prev_zh):
                parts.append(" ")
        parts.append(t)
    return "".join(parts)


def _format_typed_phrase_zh(phrase: str, t: str, *, is_param: bool) -> str:
    """Combine a Chinese phrase with its LuaLS type cleanly without stutter."""
    if t == "boolean":
        if phrase.startswith(("是否", "允许", "启用", "禁止", "忽略")):
            return f"控制{phrase}。"
        return f"是否开启{phrase}。"
    if t in ("integer", "number"):
        return f"{phrase}（数值）。" if phrase.endswith(("上限", "数量", "值", "数", "量")) else f"{phrase}的数值。"
    if t == "GameHandle":
        return "目标对象的临时句柄。" if "句柄" in phrase else f"{phrase}的临时句柄。"
    if t == "GameId":
        return f"{phrase}。" if phrase.endswith("ID") else f"{phrase}的游戏 ID。"
    if t == "string":
        return f"{phrase}。" if phrase.endswith(("ID", "名称", "文本")) else f"{phrase}的名称或 ID。"
    if t.endswith("[]"):
        return f"{phrase}。" if phrase.endswith("列表") else f"{phrase}列表。"
    if t.startswith("fun("):
        return f"{phrase}。" if phrase.endswith("回调") else f"{phrase}回调函数。"
    if t.startswith("table"):
        return f"{phrase}键值表。"
    if t.startswith("TimeDuration"):
        return f"{phrase}。" if phrase.endswith(("时长", "时间")) else f"{phrase}的持续时长。"
    if t.startswith("TimePoint"):
        return f"{phrase}。" if phrase.endswith("时刻") else f"{phrase}的游戏时刻。"
    if t.startswith(("TripointCoord", "PointCoord")):
        return f"{phrase}。" if "坐标" in phrase else f"{phrase}的地图坐标。"
    if "LocalizedText" in t:
        return f"{phrase}（支持多语言翻译）。"
    return f"指定{phrase}。" if is_param else f"对应{phrase}的配置项。"


def field_type_hint_zh(type_str: str) -> str:
    """Return a concise natural Chinese description of a LuaLS type."""
    t = type_str.strip()
    if t == "boolean":
        return "布尔值（`true` / `false`）"
    if t == "integer":
        return "整数"
    if t == "number":
        return "数值"
    if t == "string":
        return "字符串或 ID"
    if "LocalizedText" in t:
        return "可翻译文本"
    if t == "GameHandle":
        return "游戏对象临时句柄"
    if t == "GameId":
        return "带类型标签的游戏 ID"
    if t == "TripointCoord":
        return "三维地图坐标"
    if t == "PointCoord":
        return "二维地图坐标"
    if t == "TimeDuration":
        return "时间段（时长）"
    if t == "TimePoint":
        return "游戏时刻"
    if t == "UnitValue":
        return "带单位的数值"
    if t.startswith("fun("):
        return "回调函数"
    if t.endswith("[]"):
        return "列表（数组）"
    if t.startswith("table"):
        return "键值表"
    if t.startswith("'") or "|" in t:
        return "枚举取值"
    return f"`{t}` 对象"


def field_type_hint_en(type_str: str) -> str:
    """Return a plain English category label for a LuaLS field type."""
    t = type_str.strip()
    if t == "boolean":
        return "Boolean flag"
    if t == "integer":
        return "Integer value"
    if t == "number":
        return "Numeric value"
    if t == "string":
        return "String or ID"
    if "LocalizedText" in t:
        return "Translatable text"
    if t == "GameHandle":
        return "Temporary handle (`GameHandle`)"
    if t == "GameId":
        return "Typed game ID"
    if t == "TripointCoord":
        return "3D map coordinate"
    if t == "PointCoord":
        return "2D map coordinate"
    if t.startswith("fun("):
        return "Callback function"
    if t.endswith("[]"):
        return "Array list"
    if t.startswith("table"):
        return "Mapping table"
    return "Configuration field"


def synthesize_class_doc_zh(name: str) -> str:
    """Synthesize a plain Chinese summary for an unglossed class name."""
    if name.startswith("Ccb") and name.endswith("Api"):
        subject = _phrase_zh(name[3:-3])
        return f"{subject}相关接口集合。"
    if name.endswith("Options"):
        return f"配置{_phrase_zh(name[:-7])}时传入的选项表。"
    if name.endswith("Definition"):
        return f"{_phrase_zh(name[:-10])}构建器，可继续链式设置属性。"
    if name.endswith("Payload"):
        return f"触发{_phrase_zh(name[:-7])}时传入的数据表。"
    if name.endswith("Snapshot"):
        return f"{_phrase_zh(name[:-8])}的只读状态快照。"
    if name.endswith("Page"):
        return f"{_phrase_zh(name[:-4])}的分页查询结果。"
    if name.endswith("Result"):
        return f"{_phrase_zh(name[:-6])}的返回结果表。"
    for prefix, label in CLASS_PREFIX_LABELS_ZH:
        if name.startswith(prefix) and len(name) > len(prefix):
            return f"用于描述{_phrase_zh(name[len(prefix):])}的{label}。"
    return f"{_phrase_zh(name)}相关数据结构。"


def resolve_class_doc(decl: ClassDecl, language: str, glossary: dict[str, Any]) -> str:
    """Resolve a localized human-language description for a class."""
    if language == "zh_CN":
        cmap = glossary.get("classes", {})
        hmap = glossary.get("hook_classes", {})
        entry = cmap.get(decl.name) or hmap.get(decl.name)
        if isinstance(entry, dict) and entry.get("zh_CN"):
            return escape_prose(str(entry["zh_CN"]))
        return synthesize_class_doc_zh(decl.name)
    if decl.doc:
        return escape_prose(decl.doc)
    return f"Data structure for {humanize_words_en(decl.name)}."


COMMON_FIELD_DESC_ZH: dict[str, str] = {
    "ok": "是否成功（`true` 成功，`false` 失败）。",
    "value": "成功时的返回值，失败时为 `nil`。",
    "error": "失败时的错误信息（包含错误码与说明）。",
    "id": "唯一 ID。",
    "name": "显示名称。",
    "description": "说明文字。",
    "limit": "单次最多返回的条数。",
    "cursor": "翻页游标，用于接着读下一页。",
    "next_cursor": "下一页游标；为 `nil` 表示已读完。",
    "items": "本页返回的条目列表。",
    "entries": "本页返回的记录列表。",
    "truncated": "是否因数量上限被截断。",
    "count": "数量。",
    "amount": "数量或变化量。",
    "duration": "持续时长。",
    "body_part": "目标身体部位 ID。",
    "message": "提示或说明文本。",
    "code": "机器可识别的错误码或标识。",
    "symbol": "地图或列表里显示的单个字符。",
    "color": "显示颜色名（如 `c_light_cyan`）。",
    "weight": "重量。",
    "volume": "体积。",
    "price": "价格。",
    "flags": "标志列表。",
    "enabled": "是否启用。",
    "active": "当前是否处于启用状态。",
    "field_limit": "最多返回的场地效果条数。",
    "radius": "搜索或作用半径（格数）。",
    "x": "横向坐标 X。",
    "y": "纵向坐标 Y。",
    "z": "楼层高度 Z（0 为地面）。",
}


def resolve_field_desc(
    owner: str,
    fld: FieldDecl,
    language: str,
    glossary: dict[str, Any],
) -> str:
    """Resolve a natural bilingual description for a class field without boilerplate."""
    if language == "zh_CN":
        fmap = glossary.get("fields", {})
        exact = fmap.get(f"{owner}.{fld.name}")
        if isinstance(exact, dict) and exact.get("zh_CN"):
            return escape_prose(str(exact["zh_CN"]))
        wildcard = fmap.get(f"*.{fld.name}")
        if isinstance(wildcard, dict) and wildcard.get("zh_CN"):
            return escape_prose(str(wildcard["zh_CN"]))
        if fld.name.startswith("["):
            return "允许附带的其他扩展键值。"
        if fld.name in COMMON_FIELD_DESC_ZH:
            return COMMON_FIELD_DESC_ZH[fld.name]
        return _format_typed_phrase_zh(_phrase_zh(fld.name), fld.type_str.strip(), is_param=False)
    desc_parts = [p for p in (fld.doc, fld.desc) if p]
    if desc_parts:
        return escape_prose(" ".join(desc_parts))
    if fld.name.startswith("["):
        return "Additional extension key/value entries."
    return f"{field_type_hint_en(fld.type_str)} for {humanize_words_en(fld.name)}."


def synthesize_function_summary_zh(fn: FunctionDecl) -> str:
    """Synthesize a crisp, natural Chinese summary for an unglossed function."""
    name = fn.name
    owner = fn.owner
    if owner == "CcbPlatformContent":
        if name[:1].isupper():
            return f"新建{_phrase_zh(name)}构建器，配好后调用 `ccb.content.add(...)` 提交。"
        if name.startswith("define_"):
            return f"在 `*.data.lua` 里直接定义{_phrase_zh(name[7:])}。"
        if name.startswith("edit_"):
            return f"打开已有的{_phrase_zh(name[5:])}进行局部修改。"
        if name.startswith("upsert_"):
            return f"更新或新建{_phrase_zh(name[7:])}（有则改、无则加）。"
    if owner.endswith("Definition") and fn.call_sep == ":":
        if name.startswith(("has_", "is_")):
            return f"判断是否设置了{_phrase_zh(name.split('_', 1)[1])}。"
        return f"设置{_phrase_zh(name)}属性，并返回构建器本身以便链式调用。"
    if name.startswith("define_"):
        return f"定义{_phrase_zh(name[7:])}。"
    if name.startswith("edit_"):
        return f"修改已有的{_phrase_zh(name[5:])}。"
    if name.startswith("upsert_"):
        return f"更新或新建{_phrase_zh(name[7:])}。"
    if name.startswith("has_"):
        return f"判断是否拥有{_phrase_zh(name[4:])}。"
    if name.startswith("is_"):
        return f"检查是否处于{_phrase_zh(name[3:])}状态。"
    if name.startswith("can_"):
        return f"判断是否允许{_phrase_zh(name[4:])}。"
    if owner == "CcbCreaturesApi" and name == "at":
        return "查找指定地图格上的生物（角色、NPC 或怪物）。"
    if owner == "CcbCreaturesApi" and name == "avatar":
        return "获取当前玩家主角的句柄。"
    if name.startswith("get_"):
        return f"读取{_phrase_zh(name[4:])}。"
    if name.startswith("set_"):
        return f"设置{_phrase_zh(name[4:])}。"
    if name.startswith("add_"):
        return f"添加{_phrase_zh(name[4:])}。"
    if name.startswith(("remove_", "clear_", "erase_")):
        return f"移除或清除{_phrase_zh(name.split('_', 1)[1])}。"
    if name.startswith("reset_"):
        return f"重置{_phrase_zh(name[6:])}。"
    if name.startswith(("adjust_", "modify_")):
        return f"调整{_phrase_zh(name.split('_', 1)[1])}。"
    if name.startswith("count_"):
        return f"统计{_phrase_zh(name[6:])}数量。"
    if name.startswith(("find_", "search_")):
        return f"查找{_phrase_zh(name.split('_', 1)[1])}。"
    if name.startswith("register_"):
        return f"注册{_phrase_zh(name[9:])}。"
    if name.startswith("extend_"):
        return f"给已有的{_phrase_zh(name[7:])}追加新内容。"
    if name.startswith("list"):
        rest = name[4:].lstrip("_")
        return f"列出{_phrase_zh(rest)}。" if rest else "列出当前条目。"
    if name.endswith("snapshot"):
        prefix = name[:-8].rstrip("_")
        return f"读取{_phrase_zh(prefix)}的当前状态快照。" if prefix else "读取当前状态快照。"
    return f"调用{_phrase_zh(name)}。"


def display_function_call(
    fn: FunctionDecl,
    service_prefixes: dict[str, str] | None = None,
) -> str:
    """Format a friendly Lua call signature for card headings (Ren'Py style)."""
    prefix = SINGLETON_DISPLAY_PREFIX.get(fn.owner)
    if prefix is None and service_prefixes:
        prefix = service_prefixes.get(fn.owner)
    if prefix is None:
        prefix = fn.owner
    return f"{prefix}{fn.call_sep}{fn.name}({fn.raw_params})"


def allocate_unique_anchor(base: str, used_anchors: set[str]) -> str:
    """Allocate a guaranteed unique lowercase HTML anchor ID within a page."""
    clean = re.sub(r"[^a-z0-9_-]+", "-", base.lower()).strip("-") or "entry"
    candidate = clean
    suffix = 2
    while candidate in used_anchors:
        candidate = f"{clean}-{suffix}"
        suffix += 1
    used_anchors.add(candidate)
    return candidate


def resolve_function_summary(
    fn: FunctionDecl,
    language: str,
    glossary: dict[str, Any],
    *,
    is_hook_sdk: bool = False,
) -> str:
    """Resolve a plain-language 1-2 sentence summary for a function card."""
    key = f"{fn.owner}.{fn.name}"
    if language == "zh_CN":
        section = "hook_functions" if is_hook_sdk else "functions"
        entry = glossary.get(section, {}).get(key)
        if isinstance(entry, dict) and entry.get("summary_zh"):
            return escape_prose(str(entry["summary_zh"]))
        return synthesize_function_summary_zh(fn)
    if fn.doc:
        return escape_prose(fn.doc)
    return f"Perform the {humanize_words_en(fn.name)} operation on `{fn.owner}`."


COMMON_PARAM_DESC_ZH: dict[str, str] = {
    "character": "目标角色句柄（例如 `ccb.services.handles.avatar()`）。",
    "creature": "目标角色或怪物的句柄。",
    "monster": "目标怪物句柄。",
    "npc": "目标 NPC 句柄。",
    "item": "目标物品或物品 ID。",
    "item_handle": "目标物品的临时句柄。",
    "faction": "派系 ID。",
    "vehicle": "载具句柄或 ID。",
    "limit": "单次最多返回的条数，不填则用默认值。",
    "offset": "跳过的条目数，用于翻页读取。",
    "cursor": "上次返回的翻页游标，用于继续读下一页。",
    "field_limit": "最多返回的场地效果条数。",
    "options": "配置选项表。",
    "descriptor": "描述配置表。",
    "definition": "由 `ccb.content.*` 创建的构建器对象。",
    "body_part": "指定作用的身体部位 ID，不填则作用于全身。",
    "effect": "状态效果 ID（例如 `\"bleed\"`、`\"stim\"`）。",
    "duration": "持续时长（可用 `ccb.services.time.turns(...)` 生成）。",
    "delta": "增减变化量（正数增加，负数减少）。",
    "amount": "数量或数值。",
    "coord": "地图坐标。",
    "pos": "目标位置坐标。",
    "point": "二维坐标点。",
    "tripoint": "三维地图坐标。",
    "center": "中心点坐标。",
    "origin": "起点坐标。",
    "target": "目标对象或位置。",
    "id": "唯一 ID。",
    "key": "键名。",
    "value": "要写入的值。",
    "flag": "标志名。",
    "flags": "标志名列表。",
    "skill": "技能 ID。",
    "spell": "法术 ID。",
    "mutation": "突变或特性 ID。",
    "bionic": "仿生插件（CBM）ID。",
    "recipe": "配方 ID。",
    "mission": "任务句柄或 ID。",
    "camp": "营地句柄或 ID。",
    "zone": "区域句柄或 ID。",
    "radius": "作用或搜索半径（格数）。",
    "handler": "回调函数或已注册的回调名。",
    "callback": "回调函数。",
    "mod_id": "目标 Mod 的 ID。",
    "text": "要显示或处理的文本。",
    "message": "提示文本。",
    "context": "翻译上下文标签，用于区分同词不同义。",
    "singular": "单数形式的英文原文。",
    "plural": "复数形式的英文原文。",
    "count": "用于决定单复数或循环次数。",
    "arguments": "按顺序填入占位符的值数组。",
    "name": "名称。",
    "enabled": "是否启用。",
    "phase": "触发阶段名。",
    "handler_id": "通过 `ccb.runtime.handler` 注册的回调名。",
    "participants": "参与对话的角色说明。",
    "alternatives": "可选的替代材料方案。",
    "children": "要追加的子项列表。",
    "result": "配方产出结果或返回值。",
}


def resolve_param_desc(
    fn: FunctionDecl,
    param_name: str,
    param_type: str,
    param_desc: str,
    language: str,
    glossary: dict[str, Any],
    *,
    is_hook_sdk: bool = False,
) -> str:
    """Resolve a clean Ren'Py-style explanation for one function parameter."""
    key = f"{fn.owner}.{fn.name}"
    if language == "zh_CN":
        section = "hook_functions" if is_hook_sdk else "functions"
        entry = glossary.get(section, {}).get(key)
        if isinstance(entry, dict):
            pmap = entry.get("params_zh", {})
            if isinstance(pmap, dict) and pmap.get(param_name):
                return escape_prose(str(pmap[param_name]))
        if param_name == "...":
            return "按顺序传入的可变参数。"
        if param_name in COMMON_PARAM_DESC_ZH:
            return COMMON_PARAM_DESC_ZH[param_name]
        return _format_typed_phrase_zh(_phrase_zh(param_name), param_type.strip(), is_param=True)
    if param_desc:
        return escape_prose(param_desc)
    return f"Value for {humanize_words_en(param_name)}."


def render_return_desc_zh(
    ret: ReturnDecl,
    class_volume: dict[str, str],
    current_slug: str,
) -> str:
    """Format one return annotation cleanly in Ren'Py-style Chinese."""
    t = ret.type_str.strip()
    if t == "CcbResult":
        return (
            "返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，"
            "成功读 `value`，失败看 `error`。"
        )
    if t == "boolean":
        return "返回布尔值（`true` / `false`）。"
    if t == "integer":
        return "返回整数。"
    if t == "number":
        return "返回数值。"
    if t == "string":
        return "返回字符串。"
    if t in class_volume:
        link = class_link(t, class_volume, current_slug)
        if t.endswith("Definition"):
            return f"返回 {link} 构建器，可继续链式设置属性。"
        return f"返回 {link}。"
    return f"返回 {field_type_hint_zh(t)}。"


def render_function_cards(
    funcs: list[FunctionDecl],
    owner: str,
    language: str,
    glossary: dict[str, Any],
    snippets: dict[str, dict[str, Any]],
    used_anchors: set[str],
    *,
    class_volume: dict[str, str] | None = None,
    current_slug: str = "",
    service_prefixes: dict[str, str] | None = None,
    marker_prefix: str = "ccb-lua-function",
    is_hook_sdk: bool = False,
) -> list[str]:
    """Render FunctionDecl entries as Ren'Py-style per-function cards."""
    strings = TEXT[language]
    vol_map = class_volume or {}
    lines: list[str] = []
    for fn in funcs:
        key = f"{owner}.{fn.name}"
        marker = f"<!-- {marker_prefix}:{key} -->"
        anchor = allocate_unique_anchor(f"{owner}-{fn.name}", used_anchors)
        call = display_function_call(fn, service_prefixes)
        summary = resolve_function_summary(fn, language, glossary, is_hook_sdk=is_hook_sdk)
        lines.extend(
            [
                marker,
                f"#### `{call}` {{#{anchor}}}",
                "",
                summary,
                "",
                f"- **{strings['params_label']}**",
            ]
        )

        if fn.params:
            for param in fn.params:
                pdesc = resolve_param_desc(
                    fn,
                    param.name,
                    param.type_str,
                    param.desc,
                    language,
                    glossary,
                    is_hook_sdk=is_hook_sdk,
                )
                type_disp = link_type_expr(param.type_str, vol_map, current_slug)
                if language == "zh_CN":
                    opt_txt = f"，{strings['optional']}" if param.optional else ""
                    lines.append(f"    - `{param.name}`（{type_disp}{opt_txt}）— {pdesc}")
                else:
                    opt_txt = f", {strings['optional']}" if param.optional else ""
                    lines.append(f"    - `{param.name}` ({type_disp}{opt_txt}) — {pdesc}")
        elif fn.raw_params:
            for raw_p in [p.strip() for p in fn.raw_params.split(",") if p.strip()]:
                pdesc = resolve_param_desc(
                    fn, raw_p, "", "", language, glossary, is_hook_sdk=is_hook_sdk
                )
                if language == "zh_CN":
                    lines.append(f"    - `{raw_p}` — {pdesc}")
                else:
                    lines.append(f"    - `{raw_p}` — {pdesc}")
        else:
            lines.append(f"    - {strings['no_params']}")

        lines.append(f"- **{strings['returns_label']}**")
        section = "hook_functions" if is_hook_sdk else "functions"
        g_entry = glossary.get(section, {}).get(key) if language == "zh_CN" else None
        g_returns = g_entry.get("returns_zh") if isinstance(g_entry, dict) else None
        if isinstance(g_returns, list) and g_returns:
            for item in g_returns:
                lines.append(f"    - {escape_prose(str(item))}")
        elif not fn.returns or (
            len(fn.returns) == 1
            and fn.returns[0].type_str == "nil"
            and not fn.returns[0].rest
        ):
            lines.append(f"    - {strings['no_return']}")
        else:
            for ret in fn.returns:
                if language == "zh_CN":
                    lines.append(f"    - {render_return_desc_zh(ret, vol_map, current_slug)}")
                else:
                    type_disp = link_type_expr(ret.type_str, vol_map, current_slug)
                    if ret.rest:
                        lines.append(f"    - {type_disp} — {escape_prose(ret.rest)}")
                    else:
                        lines.append(f"    - {type_disp}")

        snippet = snippets.get(key)
        code_key = "code" if language == "zh_CN" else "code_en"
        snippet_code = (
            (snippet.get(code_key) or snippet.get("code"))
            if isinstance(snippet, dict)
            else None
        )
        if snippet_code:
            title_key = "title_zh" if language == "zh_CN" else "title_en"
            stitle = snippet.get(title_key, "")
            if stitle:
                sep_l, sep_r = ("（", "）") if language == "zh_CN" else (" (", ")")
                lines.append(f"- **{strings['example_label']}**{sep_l}{stitle}{sep_r}")
            else:
                lines.append(f"- **{strings['example_label']}**")
            lines.append("")
            lines.append("  ```lua")
            for code_line in str(snippet_code).rstrip("\n").splitlines():
                lines.append(f"  {code_line}" if code_line else "")
            lines.append("  ```")
        lines.append("")
    return lines


def render_content_group_table(
    funcs: list[FunctionDecl],
    owner: str,
    group_key: str,
    language: str,
    glossary: dict[str, Any],
    class_volume: dict[str, str],
    current_slug: str,
    used_anchors: set[str],
) -> list[str]:
    """Render uniform CcbPlatformContent builder families as a compact Ren'Py table."""
    strings = TEXT[language]
    lines: list[str] = []
    ex = CONTENT_GROUP_EXAMPLES.get(group_key)
    if ex:
        ex_zh, ex_en, ex_code_zh, ex_code_en = ex
        ex_intro = ex_zh if language == "zh_CN" else ex_en
        ex_code = ex_code_zh if language == "zh_CN" else ex_code_en
        lines.extend([ex_intro, "", "```lua", ex_code, "```", ""])
    headers = strings["content_table_headers"]
    lines.extend(
        [
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
        ]
    )
    for fn in funcs:
        key = f"{owner}.{fn.name}"
        marker = f"<!-- ccb-lua-function:{key} -->"
        anchor = allocate_unique_anchor(f"{owner}-{fn.name}", used_anchors)
        sig = f'<a id="{anchor}"></a>{marker}{code(display_function_call(fn))}'
        if fn.params:
            inp_parts = [
                link_type_expr(p.type_str, class_volume, current_slug)
                for p in fn.params
            ]
            inp_txt = ", ".join(inp_parts)
        elif fn.raw_params:
            inp_txt = code(fn.raw_params)
        else:
            inp_txt = strings["none"]
        summary = resolve_function_summary(fn, language, glossary)
        lines.append("| " + " | ".join(cell(v) for v in (sig, inp_txt, summary)) + " |")
    lines.append("")
    return lines


FRIENDLY_CLASS_LABELS_ZH: dict[str, str] = {
    "CcbPlatformV1": "平台根对象 · `ccb`",
    "ModDefinition": "Mod 元数据 · `ModDefinition`",
    "ModDefinitionOptions": "Mod 配置项 · `ModDefinitionOptions`",
    "CcbResult": "统一返回结果 · `CcbResult`",
    "CcbPlatformResultError": "错误详情 · `CcbPlatformResultError`",
    "GameHandle": "对象临时句柄 · `GameHandle`",
    "GameId": "类型化 ID · `GameId`",
    "GameEnum": "枚举对象 · `GameEnum`",
    "PointCoord": "二维坐标 · `PointCoord`",
    "TripointCoord": "三维坐标 · `TripointCoord`",
    "TimeDuration": "时间段 · `TimeDuration`",
    "TimePoint": "游戏时刻 · `TimePoint`",
    "UnitValue": "带单位数值 · `UnitValue`",
    "LocalizedText": "多语言文本 · `LocalizedText`",
    "NullValue": "空值占位符 · `NullValue`",
    "CcbPlatformContent": "内容构建总入口 · `ccb.content`",
    "CcbPlatformRuntime": "事件与回调入口 · `ccb.runtime`",
    "CcbPlatformServices": "快捷操作入口 · `ccb.services`",
    "CcbPlatformDialogueApi": "动态对话入口 · `ccb.dialogue`",
    "PlatformDialogueContext": "对话回调上下文 · `PlatformDialogueContext`",
    "StaticDialogueActions": "静态对话内置动作 · `dialogue_actions`",
    "StaticDialoguePredicates": "静态对话内置条件 · `dialogue_predicates`",
    "CcbPlatformState": "存档存储入口 · `ccb.state`",
    "CcbPlatformStateScope": "存档读写方法 · `ccb.state.world / character`",
    "CcbPlatformTasks": "持久定时任务 · `ccb.tasks`",
    "CcbPlatformPresentation": "非阻塞弹窗与画布 · `ccb.presentation`",
    "PlatformCanvasContext": "画布绘制接口 · `PlatformCanvasContext`",
    "ScriptMapgenContext": "脚本化地图上下文 · `ScriptMapgenContext`",
    "MapgenPatch": "地图增量补丁 · `MapgenPatch`",
}


def format_class_heading(
    decl: ClassDecl,
    language: str,
    current_slug: str,
    service_prefixes: dict[str, str] | None,
    *,
    as_helper_h4: bool = False,
) -> str:
    """Render a clean right-TOC-friendly heading while preserving exact HTML anchor ID."""
    if current_slug == "class-index":
        return f"### {decl.name}"
    anchor = decl.name.lower()
    level = "####" if as_helper_h4 else "###"
    if as_helper_h4:
        return f"{level} `{decl.name}` {{#{anchor}}}"
    svc_prefix = (service_prefixes or {}).get(decl.name)
    if svc_prefix:
        return f"{level} `{svc_prefix}` {{#{anchor}}}"
    if language == "zh_CN":
        if decl.name in FRIENDLY_CLASS_LABELS_ZH:
            return f"{level} {FRIENDLY_CLASS_LABELS_ZH[decl.name]} {{#{anchor}}}"
        if decl.name.endswith("Definition") and not decl.name.startswith("Ccb"):
            subj = _phrase_zh(decl.name[:-10])
            return f"{level} {subj}构建器 · `{decl.name}` {{#{anchor}}}"
    elif decl.name in SINGLETON_DISPLAY_PREFIX:
        return f"{level} `{SINGLETON_DISPLAY_PREFIX[decl.name]}` {{#{anchor}}}"
    return f"{level} `{decl.name}` {{#{anchor}}}"


def render_class_section(
    decl: ClassDecl,
    funcs: list[FunctionDecl],
    class_volume: dict[str, str],
    current_slug: str,
    language: str,
    commit: str,
    decl_path: str,
    glossary: dict[str, Any],
    snippets: dict[str, dict[str, Any]],
    used_anchors: set[str],
    service_prefixes: dict[str, str] | None = None,
    *,
    as_helper_h4: bool = False,
) -> list[str]:
    """Render a class section with heading, summary, fields, operators, and function cards."""
    strings = TEXT[language]
    heading = format_class_heading(
        decl, language, current_slug, service_prefixes, as_helper_h4=as_helper_h4
    )
    lines = [
        heading,
        "",
        f"<!-- ccb-lua-class:{decl.name} -->",
    ]
    meta_parts = [f"**{strings['source_line']}:** {d_lua_link(commit, decl_path, decl.line)}"]
    if decl.bases:
        base_links = ", ".join(
            class_link(base, class_volume, current_slug) for base in decl.bases
        )
        meta_parts.append(f"**{strings['inherits']}:** {base_links}")
    lines.append(" · ".join(meta_parts))
    lines.append("")
    lines.append(resolve_class_doc(decl, language, glossary))
    lines.append("")

    if decl.fields and decl.name != "CcbPlatformServices":
        headers = strings["field_headers"]
        field_table = [
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
        ]
        for fld in decl.fields:
            fname = fld.name + ("?" if fld.optional else "")
            desc = resolve_field_desc(decl.name, fld, language, glossary)
            ftype_cell = link_type_expr(fld.type_str, class_volume, current_slug)
            field_table.append(
                "| "
                + " | ".join(cell(v) for v in (code(fname), ftype_cell, desc))
                + " |"
            )
        if current_slug == "class-index" and len(decl.fields) > 15:
            summary = strings["fields_collapse_summary"].format(count=len(decl.fields))
            lines.extend(
                [
                    '<details markdown="1">',
                    f"<summary>{summary}</summary>",
                    "",
                    *field_table,
                    "",
                    "</details>",
                    "",
                ]
            )
        else:
            lines.extend([f"**{strings['fields_heading']} ({len(decl.fields)}):**", ""])
            lines.extend(field_table)
            lines.append("")

    if decl.operators:
        ops = ", ".join(code(op.signature) for op in decl.operators)
        lines.append(f"**{strings['operators_heading']}:** {ops}")
        lines.append("")

    if funcs:
        if decl.name == "CcbPlatformContent" and len(funcs) > 25:
            grouped: dict[str, list[FunctionDecl]] = defaultdict(list)
            for fn in funcs:
                grouped[content_method_group(fn.name)].append(fn)
            for group_key in ("constructors", "define", "edit", "upsert", "other"):
                group_funcs = grouped.get(group_key)
                if not group_funcs:
                    continue
                label = CONTENT_GROUP_LABELS[language][group_key]
                lines.append(f"#### {label} ({len(group_funcs)})")
                lines.append("")
                if group_key == "other":
                    lines.extend(
                        render_function_cards(
                            group_funcs,
                            decl.name,
                            language,
                            glossary,
                            snippets,
                            used_anchors,
                            class_volume=class_volume,
                            current_slug=current_slug,
                        )
                    )
                else:
                    lines.extend(
                        render_content_group_table(
                            group_funcs,
                            decl.name,
                            group_key,
                            language,
                            glossary,
                            class_volume,
                            current_slug,
                            used_anchors,
                        )
                    )
        else:
            lines.append(f"**{strings['methods_heading']} ({len(funcs)}):**")
            lines.append("")
            lines.extend(
                render_function_cards(
                    funcs,
                    decl.name,
                    language,
                    glossary,
                    snippets,
                    used_anchors,
                    class_volume=class_volume,
                    current_slug=current_slug,
                    service_prefixes=service_prefixes,
                )
            )
    return lines


def render_tutorial_links(slug: str, language: str, prefix: str) -> str:
    """Return formatted companion tutorial links for a volume or hooks page."""
    entries = TUTORIAL_LINKS.get(slug, [])
    if not entries:
        return ""
    idx = 1 if language == "zh_CN" else 2
    return " · ".join(f"[{entry[idx]}]({prefix}{entry[0]})" for entry in entries)


def render_volume_header(
    volume: dict[str, Any],
    all_volumes: list[dict[str, Any]],
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
    vol_class_count: int,
    vol_func_count: int,
    language: str,
    commit: str,
    config: dict[str, Any],
) -> list[str]:
    """Render concise Ren'Py intro, single quick-link bar, and summary marker."""
    strings = TEXT[language]
    title = volume["title"][language]
    slug = volume["slug"]
    total_classes = contract["lua_luals"]["class_count"]
    total_functions = contract["lua_luals"]["function_count"]

    quick_items = [
        f"[{strings['portal_link']}](../index.md)",
        f"[{strings['cheatsheet_link']}](../cheatsheet.md)",
        f"[{strings['hooks_link']}](../hooks-reference.md)",
        f"[{strings['index_link']}](class-index.md)",
    ]
    tut_links = render_tutorial_links(slug, language, "../../../../")
    if tut_links:
        quick_items.append(f"{strings['tutorial_label']}: {tut_links}")

    lines = [
        f"# {title}",
        "",
        strings["volume_intros"][slug],
        "",
        " · ".join(quick_items),
        "",
        (
            f"<!-- ccb-lua-api-v1-summary: total_classes={total_classes} "
            f"total_functions={total_functions} volume_classes={vol_class_count} "
            f"volume_functions={vol_func_count} -->"
        ),
        "",
    ]
    return lines


def render_entrypoint_extras(
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
    class_volume: dict[str, str],
    language: str,
    commit: str,
    glossary: dict[str, Any],
) -> list[str]:
    """Render entrypoint contract, dynamic root fields table, and collapsed native exports."""
    strings = TEXT[language]
    entry = contract["entrypoint"]
    public_root = contract["public_root"]
    root_fields = public_root.get("fields", [])
    native = contract.get("native", {})
    export_roots = native.get("export_roots", [])
    reg_files = native.get("registration_files", [])
    rf_glossary = glossary.get("root_fields", {})

    lines = [
        f"## {strings['entrypoint_title']}",
        "",
        strings["entrypoint_desc"].format(
            req=entry["require_expression"],
            root_class=entry["root_class"],
            globals=entry["global_tables"],
        ),
        "",
        f"## {strings['root_fields_title'].format(count=len(root_fields))}",
        "",
        "| " + " | ".join(strings["root_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["root_headers"]) + " |",
    ]
    root_decl = parsed.classes.get(public_root["name"])
    root_types = {f.name: f.type_str for f in root_decl.fields} if root_decl else {}
    for item in root_fields:
        fname = item["name"]
        ftype = root_types.get(fname, item["type"])
        target_name = ftype if ftype in class_volume else fname
        target = class_link(target_name, class_volume, "entrypoint-and-core")
        if target_name not in class_volume:
            target = code(ftype)
        role_entry = rf_glossary.get(fname, {})
        role = role_entry.get(language) if isinstance(role_entry, dict) else ""
        if not role:
            role = (
                f"顶层字段「{humanize_words_zh(fname)}」"
                if language == "zh_CN"
                else f"Top-level field for {humanize_words_en(fname)}"
            )
        lines.append(
            "| " + " | ".join(cell(v) for v in (code(fname), code(ftype), target, role)) + " |"
        )
    lines.extend(
        [
            "",
            f"## {strings['native_roots_title']}",
            "",
            strings["native_desc"].format(
                export_roots=len(export_roots),
                reg_files=len(reg_files),
            ),
            "",
        ]
    )
    if export_roots:
        summary = strings["native_collapse_summary"].format(count=len(export_roots))
        lines.extend(
            [
                '<details markdown="1">',
                f"<summary>{summary}</summary>",
                "",
                "| " + " | ".join(strings["native_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["native_headers"]) + " |",
            ]
        )
        for root_item in sorted(export_roots, key=lambda r: r.get("lua_name", r["id"])):
            reg = root_item.get("registration", {})
            path = reg.get("path", "")
            rline = reg.get("line", 1)
            src_url = f"{SOURCE_BASE_URL}/{commit}/{path}#L{rline}"
            src_link = f"[{code(f'{path}:{rline}')}]({src_url})" if path else strings["none"]
            lines.append(
                "| "
                + " | ".join(
                    cell(v)
                    for v in (
                        code(root_item.get("lua_name", root_item["id"])),
                        code(root_item.get("cpp_type", "")),
                        code(reg.get("installer", "")),
                        src_link,
                    )
                )
                + " |"
            )
        lines.extend(["", "</details>", ""])
    return lines


def render_content_quick_lookup(
    funcs_by_owner: dict[str, list[FunctionDecl]],
    language: str,
) -> list[str]:
    """Render Ren'Py-style summary table of CcbPlatformContent groups."""
    strings = TEXT[language]
    cfns = funcs_by_owner.get("CcbPlatformContent", [])
    grouped: dict[str, list[FunctionDecl]] = defaultdict(list)
    for fn in cfns:
        grouped[content_method_group(fn.name)].append(fn)
    lines = [
        f"## {strings['quick_lookup_title']}",
        "",
        "| " + " | ".join(strings["content_group_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["content_group_headers"]) + " |",
    ]
    for group_key in ("constructors", "define", "edit", "upsert", "other"):
        items = grouped.get(group_key, [])
        if not items:
            continue
        label = CONTENT_GROUP_LABELS[language][group_key]
        desc = CONTENT_GROUP_DESC[language][group_key]
        samples = ", ".join(code(fn.name) for fn in items[:5])
        lines.append(
            "| " + " | ".join(cell(v) for v in (label, len(items), desc, samples)) + " |"
        )
    lines.append("")
    return lines


def render_runtime_quick_lookup(
    funcs_by_owner: dict[str, list[FunctionDecl]],
    language: str,
    glossary: dict[str, Any],
) -> list[str]:
    """Render quick-lookup table for CcbPlatformRuntime methods and hooks pointer."""
    strings = TEXT[language]
    rfns = funcs_by_owner.get("CcbPlatformRuntime", [])
    lines = [
        f"> {strings['runtime_hooks_note']}",
        "",
        f"## {strings['quick_lookup_title']}: `ccb.runtime`",
        "",
        "| " + " | ".join(strings["runtime_quick_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["runtime_quick_headers"]) + " |",
    ]
    for fn in rfns:
        sig = f"ccb.runtime.{fn.name}({fn.raw_params})"
        ret = (
            code(" | ".join(r.type_str for r in fn.returns))
            if fn.returns
            else (strings["no_return"] if language == "zh_CN" else code("nil"))
        )
        desc = resolve_function_summary(fn, language, glossary)
        if fn.params:
            pitems = []
            for param in fn.params:
                opt = "?" if param.optional else ""
                pdesc = resolve_param_desc(
                    fn, param.name, param.type_str, param.desc, language, glossary
                )
                sep = " — " if language == "en" else "："
                pitems.append(f"{code(param.name + opt)}: {code(param.type_str)}{sep}{pdesc}")
            params_txt = "<br>".join(pitems)
        elif fn.raw_params:
            params_txt = code(fn.raw_params)
        else:
            params_txt = strings["no_params"]
        lines.append(
            "| "
            + " | ".join(cell(v) for v in (code(sig), params_txt, ret, desc))
            + " |"
        )
    lines.append("")
    return lines


def render_dialogue_quick_lookup(
    funcs_by_owner: dict[str, list[FunctionDecl]],
    class_volume: dict[str, str],
    language: str,
) -> list[str]:
    """Render quick-lookup summary for dialogue core APIs."""
    strings = TEXT[language]
    lines = [
        f"> {strings['dialogue_note']}",
        "",
        f"## {strings['dialogue_quick_title']}",
        "",
        "| " + " | ".join(strings["quick_entry_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["quick_entry_headers"]) + " |",
    ]
    for label, owner in (
        ("ccb.dialogue", "CcbPlatformDialogueApi"),
        ("ccb.content.dialogue_predicates", "StaticDialoguePredicates"),
        ("ccb.content.dialogue_actions", "StaticDialogueActions"),
        ("PlatformDialogueContext", "PlatformDialogueContext"),
    ):
        cnt = len(funcs_by_owner.get(owner, []))
        target = class_link(owner, class_volume, "dialogue")
        lines.append("| " + " | ".join(cell(v) for v in (code(label), target, cnt)) + " |")
    lines.append("")
    return lines


def render_stp_quick_lookup(
    funcs_by_owner: dict[str, list[FunctionDecl]],
    class_volume: dict[str, str],
    language: str,
) -> list[str]:
    """Render quick-lookup summary for state, tasks, and presentation APIs."""
    strings = TEXT[language]
    lines = [
        f"## {strings['stp_quick_title']}",
        "",
        "| " + " | ".join(strings["quick_entry_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["quick_entry_headers"]) + " |",
    ]
    for label, owner in (
        ("ccb.state.world / character", "CcbPlatformStateScope"),
        ("ccb.tasks", "CcbPlatformTasks"),
        ("ccb.presentation", "CcbPlatformPresentation"),
        ("PlatformCanvasContext", "PlatformCanvasContext"),
    ):
        cnt = len(funcs_by_owner.get(owner, []))
        target = class_link(owner, class_volume, "state-tasks-presentation")
        lines.append("| " + " | ".join(cell(v) for v in (code(label), target, cnt)) + " |")
    lines.append("")
    return lines


def render_services_directory(
    parsed: ParsedDeclarations,
    funcs_by_owner: dict[str, list[FunctionDecl]],
    class_volume: dict[str, str],
    language: str,
) -> list[str]:
    """Render one clean categorized topic directory + short example for services.md."""
    strings = TEXT[language]
    svc_decl = parsed.classes.get("CcbPlatformServices")
    if svc_decl is None:
        return []
    fields_by_name = {fld.name: fld for fld in svc_decl.fields}
    lines = [f"> {strings['services_contract_note']}", ""]
    ex = SERVICE_VOLUME_EXAMPLES.get("services")
    if ex:
        ex_zh, ex_en, ex_code_zh, ex_code_en = ex
        ex_title = ex_zh if language == "zh_CN" else ex_en
        ex_code = ex_code_zh if language == "zh_CN" else ex_code_en
        lines.extend([f"**{ex_title}**", "", "```lua", ex_code, "```", ""])
    lines.extend(
        [
            f"## {strings['services_directory_title']}",
            "",
            "| " + " | ".join(strings["service_cat_headers"]) + " |",
            "| " + " | ".join("---" for _ in strings["service_cat_headers"]) + " |",
        ]
    )

    idx = 0 if language == "zh_CN" else 1
    for topic_slug, zh_cat, en_cat, members in SERVICE_TOPIC_GROUPS:
        links: list[str] = []
        for name in members:
            fld = fields_by_name.get(name)
            if fld is None:
                continue
            target_slug = class_volume.get(fld.type_str, topic_slug)
            href = f"{target_slug}.md#{fld.type_str.lower()}"
            cnt = len(funcs_by_owner.get(fld.type_str, []))
            links.append(f"[{code(name)}]({href}) ({cnt})")
        if links:
            cat_label = zh_cat if idx == 0 else en_cat
            page_link = f"[{cat_label}]({topic_slug}.md)"
            lines.append(
                "| " + " | ".join(cell(v) for v in (cat_label, page_link, ", ".join(links))) + " |"
            )
    lines.append("")
    return lines


def render_services_topic_header(
    slug: str,
    parsed: ParsedDeclarations,
    funcs_by_owner: dict[str, list[FunctionDecl]],
    class_volume: dict[str, str],
    language: str,
) -> list[str]:
    """Render concise intro example and single sub-module jump table for services-* pages."""
    strings = TEXT[language]
    svc_decl = parsed.classes.get("CcbPlatformServices")
    if svc_decl is None:
        return []
    fields_by_name = {fld.name: fld for fld in svc_decl.fields}
    members: tuple[str, ...] = ()
    for group_slug, _, _, group_members in SERVICE_TOPIC_GROUPS:
        if group_slug == slug:
            members = group_members
            break
    lines = [f"> {strings['services_contract_note']}", ""]
    ex = SERVICE_VOLUME_EXAMPLES.get(slug)
    if ex:
        ex_zh, ex_en, ex_code_zh, ex_code_en = ex
        ex_title = ex_zh if language == "zh_CN" else ex_en
        ex_code = ex_code_zh if language == "zh_CN" else ex_code_en
        lines.extend([f"**{ex_title}**", "", "```lua", ex_code, "```", ""])
    lines.extend(
        [
            f"## {strings['quick_lookup_title']}",
            "",
            "| " + " | ".join(strings["service_vol_headers"]) + " |",
            "| " + " | ".join("---" for _ in strings["service_vol_headers"]) + " |",
        ]
    )
    for name in members:
        fld = fields_by_name.get(name)
        if fld is None:
            continue
        target_slug = class_volume.get(fld.type_str, slug)
        anchor = fld.type_str.lower()
        href = f"#{anchor}" if target_slug == slug else f"{target_slug}.md#{anchor}"
        link = f"[{code(f'ccb.services.{name}')}]({href})"
        desc_pair = SERVICE_DESCRIPTIONS.get(name)
        desc = (
            strings["none"]
            if desc_pair is None
            else (desc_pair[0] if language == "zh_CN" else desc_pair[1])
        )
        fn_count = len(funcs_by_owner.get(fld.type_str, []))
        lines.append("| " + " | ".join(cell(v) for v in (link, desc, fn_count)) + " |")
    lines.append("")
    return lines


def render_az_jump_bar(letters: list[str], anchor_prefix: str, label: str) -> str:
    """Render an A–Z jump bar linking to letter anchors."""
    links = [f"[{letter}](#{anchor_prefix}-{letter})" for letter in letters]
    return f"**{label}:** " + " · ".join(links)


def classify_static_helper(name: str) -> tuple[str, str]:
    """Classify a class-index static/helper class into a domain category."""
    for zh_label, en_label, predicate in STATIC_CATEGORY_DEFS:
        if predicate(name):
            return zh_label, en_label
    return "其他领域辅助类型", "Other Domain Helper Types"


def render_class_index_tables(
    all_volumes: list[dict[str, Any]],
    ordered_volumes: dict[str, list[str]],
    class_volume: dict[str, str],
    funcs_by_owner: dict[str, list[FunctionDecl]],
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
    language: str,
    hooks_contract: HooksContract | None = None,
) -> list[str]:
    """Render volume stats, domain categories, aliases, A–Z class/func and hooks indices."""
    strings = TEXT[language]
    vol_titles = {v["slug"]: v["title"][language] for v in all_volumes}
    lines = [
        f"## {strings['volume_summary_title']}",
        "",
        "| " + " | ".join(strings["vol_sum_headers"]) + " |",
        "| " + " | ".join("---" for _ in strings["vol_sum_headers"]) + " |",
    ]
    for vol in all_volumes:
        slug = vol["slug"]
        cnames = ordered_volumes.get(slug, [])
        fcnt = sum(len(funcs_by_owner.get(c, [])) for c in cnames)
        lines.append(
            "| "
            + " | ".join(
                cell(v)
                for v in (f"[{vol['title'][language]}]({slug}.md)", len(cnames), fcnt)
            )
            + " |"
        )
    if hooks_contract is not None:
        hooks_title = HOOKS_TEXT[language]["title"]
        lines.append(
            "| "
            + " | ".join(
                cell(v)
                for v in (
                    f"[{hooks_title}](../hooks-reference.md)",
                    len(hooks_contract.parsed.classes),
                    len(hooks_contract.parsed.functions),
                )
            )
            + " |"
        )
    lines.append("")

    remaining = ordered_volumes.get("class-index", [])
    if remaining:
        cat_buckets: dict[tuple[str, str], list[str]] = defaultdict(list)
        for cname in remaining:
            cat_buckets[classify_static_helper(cname)].append(cname)
        idx_pos = 0 if language == "zh_CN" else 1
        lines.extend(
            [
                f"## {strings['domain_index_title']}",
                "",
                "| " + " | ".join(strings["domain_index_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["domain_index_headers"]) + " |",
            ]
        )
        for key in sorted(cat_buckets, key=lambda item: (-len(cat_buckets[item]), item[idx_pos])):
            items = cat_buckets[key]
            samples = ", ".join(f"[{code(c)}](#{c.lower()})" for c in items[:5])
            lines.append(
                "| " + " | ".join(cell(v) for v in (key[idx_pos], len(items), samples)) + " |"
            )
        lines.append("")

    if hooks_contract is not None:
        lines.extend(
            [
                f"## {strings['hooks_sdk_index_title']}",
                "",
                "| " + " | ".join(strings["hooks_sdk_index_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["hooks_sdk_index_headers"]) + " |",
            ]
        )
        for cname in sorted(hooks_contract.parsed.classes):
            marker = f"<!-- ccb-hook-class-index:{cname} -->"
            dest = f"[`hooks-reference.md#{cname.lower()}`](../hooks-reference.md#{cname.lower()})"
            lines.append(
                "| "
                + " | ".join(
                    cell(v) for v in (marker + code(cname), strings["kind_class"], dest)
                )
                + " |"
            )
        for fn in sorted(hooks_contract.parsed.functions, key=lambda item: item.name):
            marker = f"<!-- ccb-hook-func-index:{fn.owner}.{fn.name} -->"
            sig = f"{fn.owner}.{fn.name}({fn.raw_params})"
            dest = "[`hooks-reference.md#sdk-functions`](../hooks-reference.md#sdk-functions)"
            lines.append(
                "| "
                + " | ".join(
                    cell(v) for v in (marker + code(sig), strings["kind_function"], dest)
                )
                + " |"
            )
        lines.append("")

    if parsed.aliases:
        lines.extend(
            [
                f"## {strings['aliases_title']} ({len(parsed.aliases)})",
                "",
                "| " + " | ".join(strings["alias_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["alias_headers"]) + " |",
            ]
        )
        for name in sorted(parsed.aliases):
            alias = parsed.aliases[name]
            marker = f"<!-- ccb-lua-alias:{alias.name} -->"
            lines.append(
                "| "
                + " | ".join(
                    cell(v)
                    for v in (
                        marker + code(alias.name),
                        code(alias.definition),
                        code(f"L{alias.line}"),
                    )
                )
                + " |"
            )
        lines.append("")

    all_classes = sorted(item["name"] for item in contract["lua_luals"]["classes"])
    cls_by_letter: dict[str, list[str]] = defaultdict(list)
    for cname in all_classes:
        cls_by_letter[cname[0].upper()].append(cname)
    cls_letters = sorted(cls_by_letter)
    lines.extend(
        [
            f"## {strings['class_index_title']} ({len(all_classes)})",
            "",
            render_az_jump_bar(cls_letters, "class-az", strings["az_jump_label"]),
            "",
        ]
    )
    for letter in cls_letters:
        lines.extend(
            [
                f'<a id="class-az-{letter}"></a>',
                "",
                f"### {letter} ({len(cls_by_letter[letter])})",
                "",
                "| " + " | ".join(strings["cls_idx_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["cls_idx_headers"]) + " |",
            ]
        )
        for cname in cls_by_letter[letter]:
            decl = parsed.classes[cname]
            slug = class_volume[cname]
            marker = f"<!-- ccb-lua-class-index:{cname} -->"
            link = f"[{code(cname)}]({slug}.md#{cname.lower()})"
            bases = ", ".join(code(b) for b in decl.bases) if decl.bases else strings["none"]
            fcnt = len(funcs_by_owner.get(cname, []))
            lines.append(
                "| "
                + " | ".join(
                    cell(v)
                    for v in (
                        marker + link,
                        f"[{vol_titles[slug]}]({slug}.md)",
                        bases,
                        len(decl.fields),
                        fcnt,
                        code(f"L{decl.line}"),
                    )
                )
                + " |"
            )
        lines.append("")

    all_funcs = sorted(
        (fn for owner in funcs_by_owner for fn in funcs_by_owner[owner]),
        key=lambda fn: (fn.owner, fn.name, fn.line),
    )
    fn_by_letter: dict[str, list[FunctionDecl]] = defaultdict(list)
    for fn in all_funcs:
        fn_by_letter[fn.owner[0].upper()].append(fn)
    fn_letters = sorted(fn_by_letter)
    lines.extend(
        [
            f"## {strings['func_index_title']} ({len(all_funcs)})",
            "",
            render_az_jump_bar(fn_letters, "func-az", strings["az_jump_label"]),
            "",
        ]
    )
    for letter in fn_letters:
        lines.extend(
            [
                f'<a id="func-az-{letter}"></a>',
                "",
                f"### {letter} ({len(fn_by_letter[letter])})",
                "",
                "| " + " | ".join(strings["fn_idx_headers"]) + " |",
                "| " + " | ".join("---" for _ in strings["fn_idx_headers"]) + " |",
            ]
        )
        for fn in fn_by_letter[letter]:
            slug = class_volume[fn.owner]
            marker = f"<!-- ccb-lua-func-index:{fn.owner}.{fn.name} -->"
            sig = f"{fn.owner}{fn.call_sep}{fn.name}({fn.raw_params})"
            owner_link = f"[{code(fn.owner)}]({slug}.md#{fn.owner.lower()})"
            ret = code(" | ".join(r.type_str for r in fn.returns)) if fn.returns else code("nil")
            lines.append(
                "| "
                + " | ".join(
                    cell(v)
                    for v in (
                        marker + code(sig),
                        owner_link,
                        f"[{vol_titles[slug]}]({slug}.md)",
                        ret,
                        code(f"L{fn.line}"),
                    )
                )
                + " |"
            )
        lines.append("")
    return lines


def render_hooks_reference(
    hooks_contract: HooksContract,
    class_volume: dict[str, str],
    all_volumes: list[dict[str, Any]],
    parsed: ParsedDeclarations,
    language: str,
    commit: str,
    config: dict[str, Any],
    glossary: dict[str, Any],
    snippets: dict[str, dict[str, Any]],
) -> str:
    """Render bilingual docs/{lang}/api/lua/v1/hooks-reference.md."""
    hstr = HOOKS_TEXT[language]
    strings = TEXT[language]
    vol_titles = {v["slug"]: v["title"][language] for v in all_volumes}
    h_parsed = hooks_contract.parsed
    h_decl_path = config["hooks_declarations_path"]
    tut_links = render_tutorial_links("hooks-reference", language, "../../../")
    quick_items = [
        f"[{strings['portal_link']}](index.md)",
        f"[{strings['cheatsheet_link']}](cheatsheet.md)",
        f"[{strings['index_link']}](reference/class-index.md)",
    ]
    if tut_links:
        quick_items.append(f"{strings['tutorial_label']}: {tut_links}")

    used_anchors: set[str] = {
        "hook-sdk-overview",
        "official-prefix-map",
        "param-schema-types",
        "sdk-classes-and-types",
        "sdk-functions",
        "engine-script-hooks",
        "hook-payload-types",
        "std-modules",
        *(c.lower() for c in h_parsed.classes),
    }

    lines = [
        f"# {hstr['title']}",
        "",
        hstr["intro"],
        "",
        " · ".join(quick_items),
        "",
        (
            f"<!-- ccb-hooks-summary: classes={len(h_parsed.classes)} "
            f"functions={len(h_parsed.functions)} "
            f"engine_hooks={len(hooks_contract.engine_hooks)} -->"
        ),
        '<a id="hook-sdk-overview"></a>',
        "",
        f"## {hstr['overview_heading']}",
        "",
        hstr["overview_body"].format(max_depth=hooks_contract.max_depth),
        "",
    ]

    if hooks_contract.prefix_map:
        lines.extend(
            [
                '<a id="official-prefix-map"></a>',
                "",
                f"## {hstr['prefix_heading']}",
                "",
                hstr["prefix_intro"],
                "",
                "| " + " | ".join(hstr["prefix_headers"]) + " |",
                "| " + " | ".join("---" for _ in hstr["prefix_headers"]) + " |",
            ]
        )
        for mod_id, prefix in hooks_contract.prefix_map:
            lines.append("| " + " | ".join((code(mod_id), code(prefix))) + " |")
        lines.append("")

    if hooks_contract.param_types:
        lines.extend(
            [
                '<a id="param-schema-types"></a>',
                "",
                f"## {hstr['schema_heading']}",
                "",
                hstr["schema_intro"],
                "",
                ", ".join(code(tok) for tok in hooks_contract.param_types),
                "",
            ]
        )

    lines.extend(
        [
            '<a id="sdk-classes-and-types"></a>',
            "",
            f"## {hstr['classes_heading']}",
            "",
        ]
    )

    for cname in sorted(h_parsed.classes):
        decl = h_parsed.classes[cname]
        lines.extend(
            [
                f"### {decl.name}",
                "",
                f"<!-- ccb-hook-class:{decl.name} -->",
                f"**{strings['source_line']}:** {d_lua_link(commit, h_decl_path, decl.line)}",
                "",
                resolve_class_doc(decl, language, glossary),
                "",
            ]
        )
        if decl.fields:
            headers = strings["field_headers"]
            lines.extend(
                [
                    "| " + " | ".join(headers) + " |",
                    "| " + " | ".join("---" for _ in headers) + " |",
                ]
            )
            for fld in decl.fields:
                fname = fld.name + ("?" if fld.optional else "")
                desc = resolve_field_desc(decl.name, fld, language, glossary)
                lines.append(
                    "| "
                    + " | ".join(cell(v) for v in (code(fname), code(fld.type_str), desc))
                    + " |"
                )
            lines.append("")

    lines.extend(
        [
            '<a id="sdk-functions"></a>',
            "",
            f"## {hstr['functions_heading']}",
            "",
            *render_function_cards(
                h_parsed.functions,
                "ccb_hooks",
                language,
                glossary,
                snippets,
                used_anchors,
                marker_prefix="ccb-hook-function",
                is_hook_sdk=True,
            ),
        ]
    )

    if hooks_contract.engine_hooks:
        eh_glossary = glossary.get("engine_hooks", {})
        lines.extend(
            [
                '<a id="engine-script-hooks"></a>',
                "",
                f"## {hstr['engine_hooks_heading']} ({len(hooks_contract.engine_hooks)})",
                "",
                hstr["engine_hooks_intro"],
                "",
                "| " + " | ".join(hstr["engine_headers"]) + " |",
                "| " + " | ".join("---" for _ in hstr["engine_headers"]) + " |",
            ]
        )
        for spec in hooks_contract.engine_hooks:
            marker = f"<!-- ccb-native-hook:{spec.name} -->"
            mode_label = hstr["observe"] if spec.mode == "observe" else hstr["intercept"]
            entry = eh_glossary.get(spec.name, {})
            when_key = "when_zh" if language == "zh_CN" else "when_en"
            when_txt = entry.get(when_key, "") if isinstance(entry, dict) else ""
            if not when_txt:
                when_txt = (
                    f"在「{humanize_words_zh(spec.name)}」时机触发。"
                    if language == "zh_CN"
                    else f"Fires on {humanize_words_en(spec.name)}."
                )
            if language == "zh_CN" and isinstance(entry, dict):
                amap = entry.get("args_zh", {})
                args_str = (
                    "<br>".join(
                        f"{code(a)}：{escape_prose(str(amap[a]))}" if a in amap else code(a)
                        for a in spec.args
                    )
                    if spec.args
                    else hstr["no_args"]
                )
                rmap = entry.get("returns_zh", {})
                res_str = (
                    "<br>".join(
                        f"{code(r)}：{escape_prose(str(rmap[r]))}" if r in rmap else code(r)
                        for r in spec.result_fields
                    )
                    if spec.result_fields
                    else hstr["no_ret_fields"]
                )
            else:
                args_str = ", ".join(code(a) for a in spec.args) if spec.args else hstr["no_args"]
                res_str = (
                    ", ".join(code(r) for r in spec.result_fields)
                    if spec.result_fields
                    else hstr["no_ret_fields"]
                )
            row = (marker + code(spec.name), mode_label, escape_prose(when_txt), args_str, res_str)
            lines.append("| " + " | ".join(cell(v) for v in row) + " |")
        lines.append("")

    hook_payloads = sorted(
        cname for cname in parsed.classes if "Hook" in cname or cname.endswith("Payload")
    )
    if hook_payloads:
        lines.extend(
            [
                '<a id="hook-payload-types"></a>',
                "",
                f"## {hstr['payload_heading']} ({len(hook_payloads)})",
                "",
                hstr["payload_intro"],
                "",
                "| " + " | ".join(hstr["payload_headers"]) + " |",
                "| " + " | ".join("---" for _ in hstr["payload_headers"]) + " |",
            ]
        )
        for cname in hook_payloads:
            decl = parsed.classes[cname]
            slug = class_volume.get(cname, "runtime-and-events")
            target = f"[`{cname}`](reference/{slug}.md#{cname.lower()})"
            vol_link = f"[{vol_titles[slug]}](reference/{slug}.md)"
            lines.append(
                "| "
                + " | ".join(
                    cell(v)
                    for v in (target, vol_link, len(decl.fields), code(f"L{decl.line}"))
                )
                + " |"
            )
        lines.append("")

    if hooks_contract.std_modules:
        std_glossary = glossary.get("std_modules", {})
        lines.extend(
            [
                '<a id="std-modules"></a>',
                "",
                f"## {hstr['std_heading']}",
                "",
                "| " + " | ".join(hstr["std_headers"]) + " |",
                "| " + " | ".join("---" for _ in hstr["std_headers"]) + " |",
            ]
        )
        for mod in hooks_contract.std_modules:
            fn_list = ", ".join(code(f) for f in mod.functions) if mod.functions else hstr["none"]
            src_url = f"{SOURCE_BASE_URL}/{commit}/{mod.source_path}"
            src_link = f"[{code(mod.source_path)}]({src_url})"
            s_entry = std_glossary.get(mod.module_name, {})
            purpose = s_entry.get(language, "") if isinstance(s_entry, dict) else ""
            if not purpose:
                purpose = mod.module_name
            lines.append(
                "| "
                + " | ".join(cell(v) for v in (code(mod.module_name), purpose, src_link, fn_list))
                + " |"
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_volume(
    volume: dict[str, Any],
    all_volumes: list[dict[str, Any]],
    ordered_volumes: dict[str, list[str]],
    class_volume: dict[str, str],
    funcs_by_owner: dict[str, list[FunctionDecl]],
    contract: dict[str, Any],
    parsed: ParsedDeclarations,
    language: str,
    commit: str,
    config: dict[str, Any],
    glossary: dict[str, Any],
    snippets: dict[str, dict[str, Any]],
    hooks_contract: HooksContract | None = None,
) -> str:
    """Render one complete reference Markdown body for the given volume and language."""
    slug = volume["slug"]
    strings = TEXT[language]
    cnames = ordered_volumes.get(slug, [])
    vol_func_count = sum(len(funcs_by_owner.get(c, [])) for c in cnames)
    used_anchors: set[str] = {c.lower() for c in cnames}

    lines = render_volume_header(
        volume,
        all_volumes,
        contract,
        parsed,
        len(cnames),
        vol_func_count,
        language,
        commit,
        config,
    )

    if slug == "entrypoint-and-core":
        lines.extend(
            render_entrypoint_extras(
                contract, parsed, class_volume, language, commit, glossary
            )
        )
    elif slug == "content":
        lines.extend(render_content_quick_lookup(funcs_by_owner, language))
    elif slug == "runtime-and-events":
        lines.extend(render_runtime_quick_lookup(funcs_by_owner, language, glossary))
    elif slug == "services":
        lines.extend(render_services_directory(parsed, funcs_by_owner, class_volume, language))
    elif slug.startswith("services-"):
        lines.extend(
            render_services_topic_header(slug, parsed, funcs_by_owner, class_volume, language)
        )
    elif slug == "dialogue":
        lines.extend(render_dialogue_quick_lookup(funcs_by_owner, class_volume, language))
    elif slug == "state-tasks-presentation":
        lines.extend(render_stp_quick_lookup(funcs_by_owner, class_volume, language))
    elif slug == "class-index":
        lines.extend(
            render_class_index_tables(
                all_volumes,
                ordered_volumes,
                class_volume,
                funcs_by_owner,
                contract,
                parsed,
                language,
                hooks_contract=hooks_contract,
            )
        )

    section_heading = {
        "entrypoint-and-core": strings["core_classes_title"],
        "services": strings["services_top_methods_title"],
        "class-index": strings["remaining_classes_title"],
    }.get(slug, strings["classes_section_title"])
    lines.extend([f"## {section_heading}", ""])

    svc_decl = parsed.classes.get("CcbPlatformServices")
    service_prefixes = (
        {fld.type_str: f"ccb.services.{fld.name}" for fld in svc_decl.fields}
        if svc_decl is not None
        else {}
    )
    decl_path = config["declarations_path"]
    split_helpers = slug not in {"entrypoint-and-core", "services", "class-index"}
    if split_helpers:
        primary_cnames = [
            c
            for c in cnames
            if funcs_by_owner.get(c)
            or c in service_prefixes
            or c in SINGLETON_DISPLAY_PREFIX
        ]
        helper_cnames = [c for c in cnames if c not in set(primary_cnames)]
    else:
        primary_cnames = list(cnames)
        helper_cnames = []

    for cname in primary_cnames:
        decl = parsed.classes[cname]
        funcs = funcs_by_owner.get(cname, [])
        lines.extend(
            render_class_section(
                decl,
                funcs,
                class_volume,
                slug,
                language,
                commit,
                decl_path,
                glossary,
                snippets,
                used_anchors,
                service_prefixes=service_prefixes,
                as_helper_h4=False,
            )
        )

    if helper_cnames:
        lines.extend([f"## {strings['helper_structs_title']} ({len(helper_cnames)})", ""])
        for cname in helper_cnames:
            decl = parsed.classes[cname]
            lines.extend(
                render_class_section(
                    decl,
                    [],
                    class_volume,
                    slug,
                    language,
                    commit,
                    decl_path,
                    glossary,
                    snippets,
                    used_anchors,
                    service_prefixes=service_prefixes,
                    as_helper_h4=True,
                )
            )

    return "\n".join(lines).rstrip() + "\n"


def render_all_volumes(
    repository: Path,
    commit: str,
    config: dict[str, Any],
    output_root: Path = ROOT,
    glossary_path: Path | None = GLOSSARY_PATH,
    snippets_path: Path | None = SNIPPETS_PATH,
) -> tuple[dict[Path, str], dict[str, Any], ParsedDeclarations]:
    """Render all bilingual reference volumes plus hooks-reference.md."""
    contract, parsed = load_and_validate_contract(repository, commit, config)
    hooks_contract = load_hooks_contract(repository, commit, config)
    glossary = load_glossary(glossary_path)
    snippets = load_snippets(snippets_path)
    ordered_volumes, class_volume, funcs_by_owner = partition_contract(contract, parsed)
    volumes = config["volumes"]
    outputs: dict[Path, str] = {}
    for volume in volumes:
        for language in LANGUAGES:
            out_path = output_root / "docs" / language / volume["path"]
            outputs[out_path] = render_volume(
                volume,
                volumes,
                ordered_volumes,
                class_volume,
                funcs_by_owner,
                contract,
                parsed,
                language,
                commit,
                config,
                glossary,
                snippets,
                hooks_contract=hooks_contract,
            )
    hooks_page = config.get("hooks_page")
    if hooks_contract is not None and isinstance(hooks_page, dict):
        for language in LANGUAGES:
            out_path = output_root / "docs" / language / hooks_page["path"]
            outputs[out_path] = render_hooks_reference(
                hooks_contract,
                class_volume,
                volumes,
                parsed,
                language,
                commit,
                config,
                glossary,
                snippets,
            )
    return outputs, contract, parsed


def report_missing_glossary(
    repository: Path,
    commit: str,
    config: dict[str, Any],
    glossary_path: Path | None = GLOSSARY_PATH,
) -> int:
    """Print coverage statistics for handcrafted zh_CN glossary entries."""
    contract, parsed = load_and_validate_contract(repository, commit, config)
    hooks_contract = load_hooks_contract(repository, commit, config)
    glossary = load_glossary(glossary_path)

    classes = sorted(item["name"] for item in contract["lua_luals"]["classes"])
    funcs = sorted(f"{item['owner']}.{item['name']}" for item in contract["lua_luals"]["functions"])
    g_classes = glossary.get("classes", {})
    g_funcs = glossary.get("functions", {})
    g_fields = glossary.get("fields", {})
    g_hooks = glossary.get("engine_hooks", {})
    g_hcls = glossary.get("hook_classes", {})
    g_hfn = glossary.get("hook_functions", {})
    g_std = glossary.get("std_modules", {})

    missing_cls = [c for c in classes if c not in g_classes]
    missing_fn = [f for f in funcs if f not in g_funcs]
    all_fields = [
        (cname, fld.name)
        for cname in classes
        for fld in parsed.classes[cname].fields
    ]
    glossed_fields = [
        pair for pair in all_fields
        if f"{pair[0]}.{pair[1]}" in g_fields or f"*.{pair[1]}" in g_fields
    ]
    print(f"classes: {len(classes) - len(missing_cls)}/{len(classes)} handcrafted")
    print(f"functions: {len(funcs) - len(missing_fn)}/{len(funcs)} handcrafted")
    print(f"fields: {len(glossed_fields)}/{len(all_fields)} handcrafted (incl. wildcard)")
    if hooks_contract is not None:
        eh_names = [s.name for s in hooks_contract.engine_hooks]
        hc_names = sorted(hooks_contract.parsed.classes)
        hf_names = [f"{fn.owner}.{fn.name}" for fn in hooks_contract.parsed.functions]
        sm_names = [m.module_name for m in hooks_contract.std_modules]
        print(
            f"engine_hooks: {sum(n in g_hooks for n in eh_names)}/{len(eh_names)} handcrafted"
        )
        print(
            f"hook_classes: {sum(n in g_hcls for n in hc_names)}/{len(hc_names)} handcrafted"
        )
        print(
            f"hook_functions: {sum(n in g_hfn for n in hf_names)}/{len(hf_names)} handcrafted"
        )
        print(f"std_modules: {sum(n in g_std for n in sm_names)}/{len(sm_names)} handcrafted")
    print("sample missing classes:", ", ".join(missing_cls[:15]))
    print("sample missing functions:", ", ".join(missing_fn[:15]))
    return 0


def split_front_matter(content: str) -> tuple[str, str]:
    """Preserve any existing YAML front matter when reading or updating pages."""
    if not content.startswith("---\n"):
        return "", content.lstrip("\n")
    end = content.find("\n---\n", 4)
    if end < 0:
        raise LuaReferenceError("unterminated generated front matter")
    boundary = end + len("\n---\n")
    return content[:boundary] + "\n", content[boundary:].lstrip("\n")


def write_outputs(outputs: dict[Path, str], check: bool, root: Path = ROOT) -> int:
    """Write or verify generated Markdown bodies while preserving front matter."""
    stale: list[Path] = []
    for path, expected_body in outputs.items():
        existing = path.read_text(encoding="utf-8") if path.exists() else ""
        front_matter, actual_body = split_front_matter(existing)
        if existing and actual_body == expected_body:
            continue
        stale.append(path)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(front_matter + expected_body, encoding="utf-8")
    if check and stale:
        for path in stale:
            try:
                rel = path.relative_to(root)
            except ValueError:
                rel = path
            print(f"stale Lua Platform v1 reference: {rel}", file=sys.stderr)
        return 1
    action = "checked" if check else "generated"
    print(f"{action} {len(outputs)} bilingual Lua Platform v1 reference pages")
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments for Lua Platform v1 reference generation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source-repo",
        type=Path,
        default=Path(os.environ["CCB_SOURCE_REPO"])
        if "CCB_SOURCE_REPO" in os.environ
        else None,
    )
    parser.add_argument("--commit", default=None)
    parser.add_argument("--config", type=Path, default=CONFIG_PATH)
    parser.add_argument("--glossary", type=Path, default=GLOSSARY_PATH)
    parser.add_argument("--snippets", type=Path, default=SNIPPETS_PATH)
    parser.add_argument("--output-root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--report-missing-glossary", action="store_true")
    parser.add_argument("--print-source-commit", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Entrypoint for Lua Platform v1 API reference generator."""
    args = parse_args(argv)
    try:
        config = load_config(args.config)
        if args.print_source_commit:
            repository = args.source_repo.resolve() if args.source_repo else None
            print(resolve_commit(repository, config, args.commit))
            return 0
        if args.source_repo is None:
            raise LuaReferenceError("--source-repo or CCB_SOURCE_REPO is required")
        repository = args.source_repo.resolve()
        commit = resolve_commit(repository, config, args.commit)
        if args.report_missing_glossary:
            return report_missing_glossary(repository, commit, config, args.glossary)
        outputs, _, _ = render_all_volumes(
            repository,
            commit,
            config,
            output_root=args.output_root.resolve(),
            glossary_path=args.glossary,
            snippets_path=args.snippets,
        )
        return write_outputs(outputs, args.check, root=args.output_root.resolve())
    except (OSError, LuaReferenceError, yaml.YAMLError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
