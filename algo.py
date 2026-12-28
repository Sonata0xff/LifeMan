

'''
0 is x
1 is y
'''
def DDA_Linear_apply(p_st : tuple[int, int], p_ed : tuple[int, int]) -> list:
    res = []
    x_tmp = 0
    y_tmp = 0
    x_plus = 0
    x_left = 0
    y_plus = 0
    y_left = 0
    x_tmp_ed = p_ed[0] - p_st[0]
    y_tmp_ed = p_ed[1] - p_st[1]
    up_bound = max(abs(x_tmp_ed), abs(y_tmp_ed))
    res.append((x_tmp + p_st[0], y_tmp + p_st[1]))
    while True:
        if x_tmp + p_st[0] == p_ed[0] and y_tmp + p_st[1] == p_ed[1]:
            break
        

    return res