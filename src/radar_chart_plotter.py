import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from math import pi
import os

class RadarChartPlotter:
    """
    雷达图绘制器 (最终修复版)
    包含：中文乱码修复 + 完整绘图逻辑
    """
    
    def __init__(self):
        # ============================================================
        # 🚑 字体修复补丁 (针对 Linux 环境)
        # ============================================================
        plt.rcParams['font.family'] = ['sans-serif']
        # 根据你之前提供的系统字体列表，优先匹配这些
        plt.rcParams['font.sans-serif'] = [
            'Noto Sans CJK SC',    # 简体中文 (首选)
            'Noto Sans CJK JP',    # 日文汉字 (备选，很多字通用)
            'AR PL UKai CN',       # 楷体
            'WenQuanYi Micro Hei', # 微米黑
            'DejaVu Sans',         # 默认英文
            'sans-serif'
        ]
        plt.rcParams['axes.unicode_minus'] = False # 解决负号显示为方块的问题
        # ============================================================

    def plot_single_radar(self, scores, classification, confidence, save_path=None, show_plot=False):
        """
        绘制单个宠物的健康雷达图
        
        Parameters:
        -----------
        scores : dict
            五维评分 {'消化力': 80, ...}
        classification : str
            分类结果名称 (如 'Ⅰ型-完美型')
        confidence : float
            置信度 (0.0 - 1.0)
        save_path : str
            保存路径
        """
        
        # 1. 准备数据
        categories = list(scores.keys())
        N = len(categories)
        
        # 为了闭合雷达图，需要把第一个点重复一次
        values = list(scores.values())
        values += values[:1]
        
        # 计算角度 (将圆周分为 N 等份)
        angles = [n / float(N) * 2 * pi for n in range(N)]
        angles += angles[:1]
        
        # 2. 创建画布
        fig = plt.figure(figsize=(9, 9))
        ax = fig.add_subplot(111, polar=True)
        
        # 设置方向：0度在顶部，顺时针旋转
        ax.set_theta_offset(pi / 2)
        ax.set_theta_direction(-1)
        
        # 3. 设置X轴标签 (维度名称)
        plt.xticks(angles[:-1], categories, size=13)
        
        # 4. 设置Y轴标签 (刻度)
        ax.set_rlabel_position(0)
        plt.yticks([20, 40, 60, 80, 100], ["20", "40", "60", "80", "100"], color="grey", size=10)
        plt.ylim(0, 100)
        
        # 5. 绘制数据线和填充
        # 根据分数高低改变颜色 (演示用，你也可以固定颜色)
        avg_score = np.mean(list(scores.values()))
        color = '#2ca02c' if avg_score >= 80 else ('#ff7f0e' if avg_score >= 60 else '#d62728')
        
        ax.plot(angles, values, linewidth=2, linestyle='solid', color=color, label='健康评分')
        ax.fill(angles, values, color=color, alpha=0.25)
        
        # 6. 添加标题和图例
        # 处理分类名称，去掉 'Type_X_' 前缀，只保留中文或易读部分
        if 'Type_' in classification:
            display_class = classification.split('_')[-1] # 尝试取最后一部分
        else:
            display_class = classification

        title_text = f"宠物肠道健康评估\n类型: {classification}\n(置信度: {confidence:.1%})"
        plt.title(title_text, size=16, y=1.08, fontweight='bold')
        
        # 7. 保存或显示
        if save_path:
            # 确保目录存在
            os.makedirs(os.path.dirname(os.path.abspath(save_path)), exist_ok=True)
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            # 只有在不需要显示时才关闭，释放内存
            if not show_plot:
                plt.close(fig)
        
        if show_plot:
            plt.show()

    def plot_radar(self, scores, save_path=None):
        """
        兼容旧代码的接口
        """
        self.plot_single_radar(scores, "未分类", 0.0, save_path)