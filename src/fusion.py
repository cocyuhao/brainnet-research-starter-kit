def fuse_features(feature_list):
# 多模态特征融合模块
import torch
import torch.nn as nn

class FeatureFusion(nn.Module):
    """多模态特征融合：特征级拼接+自适应加权"""
    def __init__(self, input_dims, fused_dim):
        super().__init__()
        self.fc = nn.Linear(sum(input_dims), fused_dim)
        self.relu = nn.ReLU()
    def forward(self, feature_list):
        # feature_list: [batch, dim1], [batch, dim2], ...
        x = torch.cat(feature_list, dim=-1)
        x = self.fc(x)
        x = self.relu(x)
        return x

def fuse_features(feature_list, fused_dim=128):
    """多模态特征融合主函数（函数式接口）"""
    input_dims = [f.shape[-1] for f in feature_list]
    fusion_model = FeatureFusion(input_dims, fused_dim)
    fused = fusion_model(feature_list)
    return fused
