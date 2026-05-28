import math
import numpy as np

def get_dot(vec1,vec2):
    if len(vec1) != len(vec2):
        raise ValueError("向量维度不一致")
    dot_sum=0
    for a,b in zip(vec1,vec2):
        dot_sum+=a*b
    return dot_sum

def get_norm(vec):
    norm_sum=0
    for a in vec:
        norm_sum+=a**2
    return np.sqrt(norm_sum)

def cos_sim(vec1,vec2):
    dot=get_dot(vec1,vec2)
    norm1=get_norm(vec1)
    norm2=get_norm(vec2)
    return dot/(norm1*norm2)

if __name__=="__main__":
    vec1=[0.5,0.5]
    vec2=[0.7,0.7]
    vec3=[0.7,0.5]
    vec4=[-0.6,-0.5]
    print("vec1和vec2的余弦相似度:",cos_sim(vec1,vec2))
    print("vec1和vec3的余弦相似度:",cos_sim(vec1,vec3))
    print("vec1和vec4的余弦相似度:",cos_sim(vec1,vec4))
