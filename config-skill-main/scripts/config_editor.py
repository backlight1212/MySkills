# -*- coding: utf-8 -*-
import json
import os
import sys
from openpyxl import load_workbook

def parse_header_structure(meta_data, header_row_count, total_cols):
    """
    统一解析 Excel 表头结构
    返回: {
        'main_var_row': 主字段定义行索引（第一个 ##var）,
        'group_var_rows': 分组标记行索引列表（后续的 ##var）,
        'group_info': {col_idx: group_name} 列到分组的映射
    }
    """
    main_var_row = None
    group_var_rows = []
    
    # 第一步：识别所有 ##var 行的角色
    for r_idx in range(header_row_count):
        first_cell = str(meta_data[r_idx].get(0) or "").strip().lower()
        if first_cell == '##var':
            if main_var_row is None:
                main_var_row = r_idx  # 第一个 ##var 是主字段定义
            else:
                group_var_rows.append(r_idx)  # 后续的 ##var 是分组标记
    
    # 第二步：构建列到分组的映射
    group_info = {}
    for r_idx in group_var_rows:
        for c_idx in range(1, total_cols):
            group_val = meta_data[r_idx].get(c_idx)
            if group_val and str(group_val).strip():
                group_info[c_idx] = str(group_val).strip()
    
    return {
        'main_var_row': main_var_row,
        'group_var_rows': group_var_rows,
        'group_info': group_info
    }

def read_target_notes(file_path):
    """读取 Target.xlsx 的备注页,返回目标类型、指标类型、操作符"""
    try:
        wb = load_workbook(file_path, data_only=True)
        
        # 检查是否有备注页
        if '备注' not in wb.sheetnames:
            return {"status": "error", "message": "未找到'备注'页"}
        
        ws = wb['备注']
        
        target_types = {}  # 目标类型
        metric_types = {}  # 指标类型
        operator_types = {}  # 操作符
        
        # 从第2行开始读取(第1行是表头)
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, values_only=True):
            # 目标ID (A列)
            target_id = row[0]
            target_desc = row[1]  # 目标描述
            target_note = row[2]  # 目标备注
            
            # 指标ID (D列)
            metric_id = row[3]
            metric_desc = row[4]  # 指标描述
            metric_note = row[5]  # 指标备注
            
            # 操作符ID (G列)
            operator_id = row[6]
            operator_desc = row[7]  # 操作符描述
            
            # 读取目标类型
            if target_id is not None and target_desc is not None:
                try:
                    tid = int(target_id) if str(target_id).isdigit() else target_id
                    desc = str(target_desc).strip()
                    if target_note and str(target_note).strip():
                        desc += f" ({str(target_note).strip()})"
                    target_types[str(tid)] = desc
                except:
                    pass
            
            # 读取指标类型
            if metric_id is not None and metric_desc is not None:
                try:
                    mid = int(metric_id) if str(metric_id).isdigit() else metric_id
                    desc = str(metric_desc).strip()
                    if metric_note and str(metric_note).strip():
                        desc += f" ({str(metric_note).strip()})"
                    metric_types[str(mid)] = desc
                except:
                    pass
            
            # 读取操作符类型
            if operator_id is not None and operator_desc is not None:
                try:
                    oid = int(operator_id) if str(operator_id).isdigit() else operator_id
                    operator_types[str(oid)] = str(operator_desc).strip()
                except:
                    pass
        
        wb.close()
        
        return {
            "status": "success",
            "mode": "read_target_notes",
            "target_types": target_types,
            "metric_types": metric_types,
            "operator_types": operator_types
        }
        
    except Exception as e:
        return {"status": "error", "message": f"读取备注页失败: {str(e)}"}

def read_buff_notes(file_path):
    """读取 Buff.xlsx 的备注页,返回效果类型、触发类型、条件、取值类型"""
    try:
        wb = load_workbook(file_path, data_only=True)
        
        # 检查是否有备注页
        if '备注' not in wb.sheetnames:
            return {"status": "error", "message": "未找到'备注'页"}
        
        ws = wb['备注']
        
        effect_types = {}  # 效果类型
        effect_params = {}  # 效果参数说明
        trigger_types = {}  # 触发类型（时机）
        condition_types = {}  # 条件类型
        value_types = {}  # 取值类型
        
        # 从第2行开始读取（第1行可能是空行）
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, values_only=True):
            # 效果ID (A列)
            effect_id = row[0]
            effect_desc = row[1]  # 效果描述
            effect_param = row[2]  # 效果参数
            
            # 时机ID (E列)
            trigger_id = row[4]
            trigger_desc = row[5]  # 时机描述
            trigger_param = row[6]  # 时机参数
            
            # 条件ID (I列)
            condition_id = row[8]
            condition_desc = row[9]  # 条件描述
            
            # 取值类型 (L列)
            value_id = row[11]
            value_desc = row[12]
            
            # 读取效果类型
            if effect_id is not None and effect_desc is not None:
                try:
                    eid = int(effect_id) if str(effect_id).isdigit() else effect_id
                    effect_types[str(eid)] = str(effect_desc).strip()
                except:
                    pass
            
            # 读取效果参数说明
            if effect_id is not None and effect_param is not None:
                try:
                    eid = int(effect_id) if str(effect_id).isdigit() else effect_id
                    param_desc = str(effect_param).strip()
                    if param_desc:
                        effect_params[str(eid)] = param_desc
                except:
                    pass
            
            # 读取触发类型（时机）
            if trigger_id is not None and trigger_desc is not None:
                try:
                    tid = int(trigger_id) if str(trigger_id).isdigit() else trigger_id
                    desc = str(trigger_desc).strip()
                    if trigger_param and str(trigger_param).strip():
                        desc += f" (参数: {str(trigger_param).strip()})"
                    trigger_types[str(tid)] = desc
                except:
                    pass
            
            # 读取条件类型
            if condition_id is not None and condition_desc is not None:
                try:
                    cid = int(condition_id) if str(condition_id).isdigit() else condition_id
                    condition_types[str(cid)] = str(condition_desc).strip()
                except:
                    pass
            
            # 读取取值类型（独立存储，不与条件绑定）
            if value_id is not None and value_desc is not None:
                try:
                    value_types[str(value_id)] = str(value_desc).strip()
                except:
                    pass
        
        wb.close()
        
        return {
            "status": "success",
            "mode": "read_buff_notes",
            "effect_types": effect_types,
            "effect_params": effect_params,
            "trigger_types": trigger_types,
            "condition_types": condition_types,
            "value_types": value_types
        }
        
    except Exception as e:
        return {"status": "error", "message": f"读取备注页失败: {str(e)}"}

def parse_kv_table(wb_all, file_path, action, args):
    """【解耦处理器 1】专门处理像 CommonClient.xlsx 这样的纵向 KV 常量表"""
    ws = wb_all.active
    total_rows = ws.max_row
    total_cols = ws.max_column
    
    # 扫描第一行定位所有的关键列标识
    max_check_cols = min(4, total_cols)
    first_row_cells = [str(ws.cell(row=1, column=c+1).value or "").strip().lower() for c in range(max_check_cols)]
    
    kv_var_col, kv_type_col, kv_desc_col = 1, 2, 3 # 默认保底 (openpyxl 从 1 开始)
    for c_idx, cell in enumerate(first_row_cells):
        col_num = c_idx + 1
        if '##column#var' in cell or cell == '##var': kv_var_col = col_num
        elif '##type' in cell: kv_type_col = col_num
        elif cell == '##': kv_desc_col = col_num

    # --------- 分流 0.5：读取 Buff 备注页 ---------
    if action == "read_buff_notes":
        return read_buff_notes(file_path)

    # --------- 分流 0.6：读取 Target 备注页 ---------
    if action == "read_target_notes":
        return read_target_notes(file_path)

    # --------- 分流 1：读取样例数据 ---------
    if action == "read_samples":
        samples = []
        try:
            custom_count = int(args.get("row_count", 3))
        except (ValueError, TypeError):
            custom_count = 3

        row_locator = args.get("row_locator")
            
        # 从第 3 行开始遍历真实常量数据
        data_start_idx = 3
        data_end_idx = min(data_start_idx + custom_count - 1, total_rows)
        
        for r_idx in range(data_start_idx, data_end_idx + 1):
            raw_var = ws.cell(row=r_idx, column=kv_var_col).value
            raw_type = ws.cell(row=r_idx, column=kv_type_col).value if kv_type_col <= total_cols else "string"
            raw_desc = ws.cell(row=r_idx, column=kv_desc_col).value if kv_desc_col <= total_cols else ""
            
            if raw_var is None or str(raw_var).strip() == "" or str(raw_var).strip().startswith('#'):
                continue
                
            # 如果传了行搜索定位器，过滤掉不符合条件的行
            #if row_locator and str(row_locator).strip() != str(raw_var).strip():
            #    continue 

            # 如果传了行搜索定位器，过滤掉不符合条件的行（包含匹配）
            if row_locator and str(row_locator).strip() not in str(raw_var).strip():
                continue 

            # 常量表的特殊规约：我们将常量的 Name 作为 Key 映射给 AI 看
            samples.append({
                "var_name": str(raw_var).strip(),
                "type": str(raw_type).strip() if raw_type is not None else "string",
                "desc": str(raw_desc).strip() if raw_desc is not None else ""
            })
        return {"status": "success", "mode": "read_samples", "data_samples": samples}

    # --------- 分流 1.5：获取字段列表 ---------
    elif action == "list_fields":
        fields_list = []
        for r_idx in range(3, total_rows + 1):
            raw_var = ws.cell(row=r_idx, column=kv_var_col).value
            raw_type = ws.cell(row=r_idx, column=kv_type_col).value if kv_type_col <= total_cols else "string"
            raw_desc = ws.cell(row=r_idx, column=kv_desc_col).value if kv_desc_col <= total_cols else ""
            
            if raw_var is None or str(raw_var).strip() == "" or str(raw_var).strip().startswith('#'):
                continue
            
            fields_list.append({
                "field_name": str(raw_var).strip(),
                "field_type": str(raw_type).strip() if raw_type is not None else "string",
                "description": str(raw_desc).strip() if raw_desc is not None else ""
            })
        
        return {"status": "success", "mode": "list_fields", "fields": fields_list}

    # --------- 分流 2：执行数值修改或原位验证 ---------
    elif action in ["update_value", "verify_value"]:
        row_locator = args.get("row_locator") # 对于常量表，row_locator 就是常量英文名
        
        target_row_indices = []
        for r_idx in range(3, total_rows + 1):
            # KV 表只搜索 var_name 列(第一列)
            if str(ws.cell(row=r_idx, column=kv_var_col).value or "").strip() == str(row_locator).strip():
                target_row_indices.append(r_idx)
        
        if len(target_row_indices) == 0:
            return {"status": "error", "message": f"在常量表中未找到目标常量名: '{row_locator}'"}
        
        # 如果匹配到多行，返回所有匹配行
        if len(target_row_indices) > 1:
            matched_rows = []
            for idx in target_row_indices:
                raw_var = ws.cell(row=idx, column=kv_var_col).value
                raw_type = ws.cell(row=idx, column=kv_type_col).value if kv_type_col <= total_cols else "string"
                raw_desc = ws.cell(row=idx, column=kv_desc_col).value if kv_desc_col <= total_cols else ""
                matched_rows.append({
                    "var_name": str(raw_var).strip(),
                    "type": str(raw_type).strip() if raw_type is not None else "string",
                    "desc": str(raw_desc).strip() if raw_desc is not None else ""
                })
            
            return {
                "status": "warning",
                "message": f"在常量表中找到 {len(target_row_indices)} 行匹配 '{row_locator}'，请使用更精确的 row_locator",
                "matched_rows": matched_rows
            }
        
        target_row_idx = target_row_indices[0]

        # 常量表的值列：找第一个不是 var/type/desc 的列
        value_col_idx = None
        for c_idx in range(1, total_cols + 1):
            if c_idx not in [kv_var_col, kv_type_col, kv_desc_col]:
                value_col_idx = c_idx
                break
        
        if value_col_idx is None:
            return {"status": "error", "message": "无法确定常量表的值列位置"}
        
        if action == "update_value":
            new_value = args.get("new_value")
            
            # openpyxl 行列索引从 1 开始
            cell = ws.cell(row=target_row_idx, column=value_col_idx)
            
            # 保留原有格式，只修改值
            old_number_format = cell.number_format
            old_font = cell.font
            old_alignment = cell.alignment
            
            cell.value = new_value
            
            # 恢复格式
            if old_number_format:
                cell.number_format = old_number_format
            
            wb_all.save(file_path)
            return {"status": "success", "message": f"修改指令已执行，请发起 verify_value 进行原位复核。"}
            
        elif action == "verify_value":
            # 重新加载工作簿以获取最新值
            wb_verify = load_workbook(file_path, data_only=True)
            ws_verify = wb_verify.active
            current_real_value = ws_verify.cell(row=target_row_idx, column=value_col_idx).value
            wb_verify.close()
            return {
                "status": "success",
                "mode": "verify_value",
                "table": os.path.basename(file_path),
                "row": row_locator,
                "current_value": str(current_real_value).strip() if current_real_value is not None else ""
            }


def handle_config_tool(args):

    try:
        file_path = args.get("target_file")
        action = args.get("action")
        
        if not file_path or not os.path.exists(file_path):
            return {"status": "error", "message": f"找不到目标文件: {file_path}"}

        # 加载工作簿
        wb_all = load_workbook(file_path, data_only=True)

        # ==================== STEP 1: 精确双模前置判定 ====================
        ws = wb_all.active
        total_rows = ws.max_row
        total_cols = ws.max_column
        
        max_check_cols = min(4, total_cols)
        first_row_cells = [str(ws.cell(row=1, column=c+1).value or "").strip().lower() for c in range(max_check_cols)]
        
        is_kv_table = False
        for cell in first_row_cells:
            if '##column#var' in cell or '##type' in cell:
                # 只要第一行横向出现了这些复合结构特征，直接切入纵向常量表处理器
                is_kv_table = True
                break

        if is_kv_table:
            result = parse_kv_table(wb_all, file_path, action, args)
            wb_all.close()
            return result

        # --------- 分流 0.5：读取 Buff 备注页（通用表也支持） ---------
        if action == "read_buff_notes":
            wb_all.close()
            return read_buff_notes(file_path)

        # --------- 分流 0.6：读取 Target 备注页（通用表也支持） ---------
        if action == "read_target_notes":
            wb_all.close()
            return read_target_notes(file_path)

        # ==================== STEP 2: 横向大表常规处理器（你原本的优秀逻辑） ====================
        header_row_count = 0
        for idx in range(min(10, total_rows)):
            row_cells = [str(ws.cell(row=idx+1, column=col+1).value or "") for col in range(min(3, total_cols))]
            if any('##' in cell for cell in row_cells):
                header_row_count = idx + 1
            else:
                if header_row_count > 0: break

        if header_row_count < 1:
            return {"status": "error", "message": "未检测到合法的表头区域"}

        # 构建元数据字典(模拟 df_meta)
        meta_data = []  # meta_data[row_idx][col_idx] = value
        for r_idx in range(header_row_count):
            row_data = {}
            for c_idx in range(total_cols):
                row_data[c_idx] = ws.cell(row=r_idx+1, column=c_idx+1).value
            meta_data.append(row_data)
        
        # 填充第一列的空白值(ffill 效果)
        last_val = None
        for r_idx in range(header_row_count):
            if meta_data[r_idx][0] is None or str(meta_data[r_idx][0]).strip() == "":
                meta_data[r_idx][0] = last_val
            else:
                last_val = meta_data[r_idx][0]

        var_row_idx = 0
        for r_idx in range(header_row_count):
            if str(meta_data[r_idx][0] or "").strip().lower() == "##var":
                var_row_idx = r_idx
                break

        fields = []
        field_name_count = {}  # 用于跟踪字段名出现次数
        current_main_field = None  # 追踪当前主字段
        
        # 第一步：扫描每个主字段下有多少个子列
        main_field_child_count = {}  # {main_field: child_count}
        temp_current_main = None
        for c_idx in range(1, total_cols):
            val = meta_data[var_row_idx].get(c_idx)
            if val is not None and str(val).strip() != "":
                temp_current_main = str(val).strip()
                if temp_current_main not in main_field_child_count:
                    main_field_child_count[temp_current_main] = 0
            elif temp_current_main:
                sub_val = meta_data[header_row_count - 1].get(c_idx) if header_row_count >= 4 else None
                if sub_val is not None and str(sub_val).strip() != "":
                    main_field_child_count[temp_current_main] = main_field_child_count.get(temp_current_main, 0) + 1
        
        # 第二步：生成字段名
        current_main_field = None
        for c_idx in range(1, total_cols):
            val = meta_data[var_row_idx].get(c_idx)
            if val is None or str(val).strip() == "":
                # ##var 行为空，使用当前主字段
                if header_row_count >= 4:
                    sub_val = meta_data[header_row_count - 1].get(c_idx)
                    if sub_val is not None and str(sub_val).strip() != "":
                        # 最后一行有子字段名
                        if current_main_field is None:
                            current_main_field = "unknown"
                        
                        # 检查这个主字段有多少个子列
                        child_count = main_field_child_count.get(current_main_field, 0)
                        
                        if child_count > 1:
                            # 多个子列，使用 主字段.子字段 格式
                            base_name = f"{current_main_field}.{str(sub_val).strip()}"
                        else:
                            # 只有1个子列，直接使用子字段名
                            base_name = str(sub_val).strip()
                        
                        # 如果字段名重复，添加索引
                        if base_name in field_name_count:
                            field_name_count[base_name] += 1
                            fields.append(f"{base_name}_{field_name_count[base_name]}")
                        else:
                            field_name_count[base_name] = 1
                            fields.append(base_name)
                        continue
                    else:
                        # 最后一行也没有子字段名，使用主字段名
                        if current_main_field is None:
                            current_main_field = "unknown"
                        
                        if current_main_field in field_name_count:
                            field_name_count[current_main_field] += 1
                            fields.append(f"{current_main_field}_{field_name_count[current_main_field]}")
                        else:
                            field_name_count[current_main_field] = 1
                            fields.append(current_main_field)
                        continue
                
                # header_row_count < 4 的情况
                if current_main_field is None:
                    current_main_field = "unknown"
                
                if current_main_field in field_name_count:
                    field_name_count[current_main_field] += 1
                    fields.append(f"{current_main_field}_{field_name_count[current_main_field]}")
                else:
                    field_name_count[current_main_field] = 1
                    fields.append(current_main_field)
            else:
                # ##var 行有值，这是一个新的主字段
                main_field = str(val).strip()
                current_main_field = main_field  # 更新当前主字段
                
                # 检查最后一行是否有子字段名
                sub_val = meta_data[header_row_count - 1].get(c_idx) if header_row_count >= 4 else None
                if sub_val is not None and str(sub_val).strip() != "":
                    # 最后一行有子字段名
                    # 检查这个主字段有多少个子列
                    child_count = main_field_child_count.get(main_field, 0)
                    
                    if child_count > 1:
                        # 多个子列，使用 主字段.子字段 格式
                        base_name = f"{main_field}.{str(sub_val).strip()}"
                    else:
                        # 只有1个子列，直接使用子字段名
                        base_name = str(sub_val).strip()
                    
                    # 如果字段名重复，添加索引
                    if base_name in field_name_count:
                        field_name_count[base_name] += 1
                        fields.append(f"{base_name}_{field_name_count[base_name]}")
                    else:
                        field_name_count[base_name] = 1
                        fields.append(base_name)
                else:
                    # 最后一行没有子字段名，直接使用主字段名
                    if main_field in field_name_count:
                        field_name_count[main_field] += 1
                        fields.append(f"{main_field}_{field_name_count[main_field]}")
                    else:
                        field_name_count[main_field] = 1
                        fields.append(main_field)

        if action == "list_fields":
            fields_list = []
            
            # 统一解析表头结构
            header_struct = parse_header_structure(meta_data, header_row_count, total_cols)
            group_info = header_struct['group_info']
            
            # 为每个字段填充分组信息（遍历已生成的 fields，而不是所有列）
            current_group = None
            for field_idx, f_name in enumerate(fields):
                # 计算对应的列索引（field_idx + 1，因为 fields 从列 1 开始）
                c_idx = field_idx + 1
                
                # 更新当前分组
                if c_idx in group_info:
                    current_group = group_info[c_idx]
                
                # 尝试获取字段类型（从 ##type 行）
                field_type = ""
                for r_idx in range(header_row_count):
                    cell_val = str(meta_data[r_idx].get(c_idx) or "").strip().lower()
                    if cell_val == "##type" or (r_idx > 0 and str(meta_data[r_idx].get(0) or "").strip().lower() == "##type"):
                        # 找到 type 行，获取该列的值
                        type_row_idx = r_idx
                        if r_idx == 0:
                            # type 在第一行，需要找到实际的 type 行
                            for check_idx in range(header_row_count):
                                if str(meta_data[check_idx].get(0) or "").strip().lower() == "##type":
                                    type_row_idx = check_idx
                                    break
                        type_val = meta_data[type_row_idx].get(c_idx)
                        field_type = str(type_val).strip() if type_val is not None else ""
                        break
                
                # 尝试获取字段描述（从 ## 行或 desc 行）
                description = ""
                for r_idx in range(header_row_count):
                    cell_val = str(meta_data[r_idx].get(0) or "").strip().lower()
                    if cell_val == "##" or cell_val == "##desc" or cell_val == "##comment":
                        desc_val = meta_data[r_idx].get(c_idx)
                        description = str(desc_val).strip() if desc_val is not None else ""
                        break
                
                field_info = {
                    "field_name": f_name,
                    "field_type": field_type,
                    "description": description
                }
                
                # 如果有分组信息，添加到返回结果
                if current_group:
                    field_info["excel_group"] = current_group
                
                fields_list.append(field_info)
            
            wb_all.close()
            return {"status": "success", "mode": "list_fields", "fields": fields_list}

        elif action == "read_samples":
            samples = []
            row_locator = args.get("row_locator") # 提取高精度行检索关键字
            column_locator = args.get("column_locator")  # 可选:指定在哪个字段搜索
            data_start_idx = header_row_count + 1  # openpyxl 从 1 开始
                    
            # 如果传了 row_locator，开启"精准关键字搜寻模式"
            if row_locator and str(row_locator).strip() != "":
                search_key = str(row_locator).strip()
                        
                # 如果指定了 column_locator,只在该列搜索
                if column_locator:
                    column_locator_idx = None
                    for field_idx, f_name in enumerate(fields):
                        if f_name == str(column_locator).strip():
                            column_locator_idx = field_idx + 2  # openpyxl 从 1 开始，fields 从列 1 开始
                            break
                            
                    if column_locator_idx is None:
                        wb_all.close()
                        return {"status": "error", "message": f"未能在表中找到 column_locator 指定的列: '{column_locator}'"}
                            
                    # 只搜索指定列(模糊匹配)
                    for r_idx in range(data_start_idx, total_rows + 1):
                        cell_val = ws.cell(row=r_idx, column=column_locator_idx).value
                        cell_str = str(cell_val) if cell_val is not None else ""
                        if search_key in cell_str.strip():  # 模糊匹配: 包含就匹配
                            row_dict = {}
                            for field_idx, f_name in enumerate(fields):
                                c_idx = field_idx + 1
                                cell_val = ws.cell(row=r_idx, column=c_idx+1).value
                                row_dict[f_name] = str(cell_val).strip() if cell_val is not None else ""
                            samples.append(row_dict)
                else:
                    # 未指定 column_locator,全表搜索(模糊匹配)
                    for r_idx in range(data_start_idx, total_rows + 1):
                        row_values = []
                        for c_idx_inner in range(1, total_cols + 1):
                            cell_val = ws.cell(row=r_idx, column=c_idx_inner).value
                            row_values.append(str(cell_val) if cell_val is not None else "")
                        # 模糊匹配: 只要任何一列包含 search_key 就匹配
                        if any(search_key in str(val).strip() for val in row_values):
                            row_dict = {}
                            for field_idx, f_name in enumerate(fields):
                                c_idx = field_idx + 1
                                cell_val = ws.cell(row=r_idx, column=c_idx+1).value
                                row_dict[f_name] = str(cell_val).strip() if cell_val is not None else ""
                            samples.append(row_dict)
                        
                wb_all.close()
                
                # 构建字段分组映射（用于 read_samples 返回）
                header_struct = parse_header_structure(meta_data, header_row_count, total_cols)
                group_info = header_struct['group_info']
                
                field_group_map = {}
                current_group = None
                for field_idx, f_name in enumerate(fields):
                    c_idx = field_idx + 1
                    # 检查是否是分组标记列
                    if c_idx in group_info:
                        current_group = group_info[c_idx]
                    
                    if current_group:
                        field_group_map[f_name] = current_group
                
                result = {"status": "success", "mode": "read_samples_by_locator", "locator": search_key, "data_samples": samples}
                
                # 如果有分组信息，添加到返回结果
                if field_group_map:
                    result["field_group_map"] = field_group_map
                
                return result
                
            # 策略 B：如果不传 row_locator，按原计划读取前 N 行进行整体格式参考
            else:
                try: custom_count = int(args.get("row_count", 3))
                except (ValueError, TypeError): custom_count = 3
                
                actual_data_rows_available = total_rows - header_row_count
                if actual_data_rows_available <= 0:
                    wb_all.close()
                    return {"status": "success", "mode": "read_samples_by_range", "data_samples": []}
                
                data_end_idx = min(data_start_idx + custom_count - 1, total_rows)
                for r_idx in range(data_start_idx, data_end_idx + 1):
                    row_dict = {}
                    for field_idx, f_name in enumerate(fields):
                        c_idx = field_idx + 1
                        cell_val = ws.cell(row=r_idx, column=c_idx+1).value
                        row_dict[f_name] = str(cell_val).strip() if cell_val is not None else ""
                    samples.append(row_dict)
                wb_all.close()
                
                # 构建字段分组映射
                header_struct = parse_header_structure(meta_data, header_row_count, total_cols)
                group_info = header_struct['group_info']
                
                field_group_map = {}
                current_group = None
                for field_idx, f_name in enumerate(fields):
                    c_idx = field_idx + 1
                    # 检查是否是分组标记列
                    if c_idx in group_info:
                        current_group = group_info[c_idx]
                    
                    if current_group:
                        field_group_map[f_name] = current_group
                
                result = {"status": "success", "mode": "read_samples_by_range", "data_samples": samples}
                
                # 如果有分组信息，添加到返回结果
                if field_group_map:
                    result["field_group_map"] = field_group_map
                
                return result


        elif action in ["update_value", "verify_value"]:
            row_locator = args.get("row_locator")
            field_name = args.get("field_name")

            if not row_locator or not field_name:
                wb_all.close()
                return {"status": "error", "message": "缺失 row_locator 或 field_name 参数"}
            
            # 检查 row_locator 是否为空字符串
            if str(row_locator).strip() == "":
                wb_all.close()
                return {"status": "error", "message": "row_locator 不能为空字符串"}

            clean_field_name = str(field_name).split(".")[-1] if "." in str(field_name) else str(field_name)

            target_col_idx = None
            # 优先精确匹配完整字段名
            for field_idx, f in enumerate(fields):
                if f == str(field_name).strip():
                    target_col_idx = field_idx + 2  # openpyxl 从 1 开始，fields 从列 1 开始
                    break
            
            # 如果精确匹配失败，尝试用 clean_field_name 匹配
            if target_col_idx is None:
                for r_idx in [var_row_idx, header_row_count - 1]:
                    if r_idx < header_row_count:
                        for c_idx in range(1, total_cols):
                            if str(ws.cell(row=r_idx+1, column=c_idx+1).value or "").strip() == clean_field_name:
                                target_col_idx = c_idx + 1  # openpyxl 从 1 开始
                                break

            if target_col_idx is None:
                wb_all.close()
                return {"status": "error", "message": f"未能在表中找到对应列: '{field_name}'"}

            target_row_indices = []
            row_locator = str(row_locator).strip()
            column_locator = args.get("column_locator")  # 可选:指定在哪个字段搜索
            
            # update_value/verify_value 必须指定 column_locator 进行精确匹配
            if not column_locator:
                wb_all.close()
                return {"status": "error", "message": "update_value/verify_value 操作必须指定 column_locator 参数以精确定位"}
            
            for r_idx in range(header_row_count + 1, total_rows + 1):
                # 找到 column_locator 对应的列索引
                column_locator_idx = None
                for field_idx, f_name in enumerate(fields):
                    if f_name == str(column_locator).strip():
                        column_locator_idx = field_idx + 2  # openpyxl 从 1 开始，fields 从列 1 开始
                        break
                
                if column_locator_idx is None:
                    wb_all.close()
                    return {"status": "error", "message": f"未能在表中找到 column_locator 指定的列: '{column_locator}'"}
                
                # update_value/verify_value 必须精确匹配，不允许模糊匹配
                cell_val = ws.cell(row=r_idx, column=column_locator_idx).value
                cell_str = str(cell_val) if cell_val is not None else ""
                if str(row_locator).strip() == cell_str.strip():
                    target_row_indices.append(r_idx)

            if len(target_row_indices) == 0:
                wb_all.close()
                return {"status": "error", "message": f"未能在数据区定位到行: '{row_locator}'"}
            
            # 如果匹配到多行，返回所有匹配行的数据，让 AI 选择
            if len(target_row_indices) > 1:
                matched_rows = []
                for idx in target_row_indices:
                    row_data = {}
                    for field_idx, f_name in enumerate(fields):
                        c_idx = field_idx + 1
                        cell_val = ws.cell(row=idx, column=c_idx+1).value
                        row_data[f_name] = str(cell_val).strip() if cell_val is not None else ""
                    matched_rows.append(row_data)
                
                wb_all.close()
                return {
                    "status": "warning",
                    "message": f"找到 {len(target_row_indices)} 行匹配 '{row_locator}'，请使用更精确的 row_locator (如 ID)",
                    "matched_rows": matched_rows
                }

            if action == "update_value":
                new_value = args.get("new_value")
                converted_value = new_value
                try:
                    if str(new_value).isdigit(): converted_value = int(new_value)
                    elif str(new_value).replace('.', '', 1).isdigit(): converted_value = float(new_value)
                except (ValueError, TypeError, AttributeError):
                    pass

                # openpyxl 行列索引从 1 开始
                target_row_idx = target_row_indices[0]
                cell = ws.cell(row=target_row_idx, column=target_col_idx)
                
                # 保留原有格式，只修改值
                old_number_format = cell.number_format
                
                cell.value = converted_value
                
                # 恢复数字格式
                if old_number_format:
                    cell.number_format = old_number_format
                
                wb_all.save(file_path)
                wb_all.close()
                return {"status": "success", "message": f"修改指令已执行，请发起 verify_value 进行原位复核。"}

            elif action == "verify_value":
                # 重新加载工作簿以获取最新值
                wb_verify = load_workbook(file_path, data_only=True)
                ws_verify = wb_verify.active
                target_row_idx = target_row_indices[0]
                current_real_value = ws_verify.cell(row=target_row_idx, column=target_col_idx).value
                wb_verify.close()
                
                wb_all.close()
                return {
                    "status": "success",
                    "mode": "verify_value",
                    "table": os.path.basename(file_path),
                    "row": row_locator,
                    "field": field_name,
                    "current_value": str(current_real_value).strip() if current_real_value is not None else ""
                }

        else:
            wb_all.close()
            return {"status": "error", "message": f"未知的行为类型: {action}"}

    except Exception as e:
        return {"status": "error", "message": f"执行崩溃: {str(e)}"}


if __name__ == "__main__":
    # 配置标准输出为 UTF-8 编码，避免中文乱码
    import io
    import sys
    import argparse
    
    # Windows 兼容：强制设置 UTF-8 编码
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
    else:
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='游戏配置表编辑器')
    parser.add_argument('--target_file', type=str, help='配置文件路径')
    parser.add_argument('--action', type=str, required=True, 
                       choices=['list_fields', 'read_samples', 'read_buff_notes', 
                               'read_target_notes', 'update_value', 'verify_value'],
                       help='操作类型')
    parser.add_argument('--row_count', type=int, help='读取前N行(仅 read_samples)')
    parser.add_argument('--row_locator', type=str, help='行定位值(用于定位行)')
    parser.add_argument('--column_locator', type=str, help='列定位字段(在哪个字段搜索 row_locator)')
    parser.add_argument('--field_name', type=str, help='目标字段(要读取/修改的字段)')
    parser.add_argument('--new_value', type=str, help='新值(要写入的值)')
    
    args = parser.parse_args()
    
    # 构建参数字典
    params = {
        'target_file': args.target_file,
        'action': args.action,
    }
    
    # 只添加非 None 的参数
    if args.row_count is not None:
        params['row_count'] = args.row_count
    if args.row_locator is not None:
        params['row_locator'] = args.row_locator
    if args.column_locator is not None:
        params['column_locator'] = args.column_locator
    if args.field_name is not None:
        params['field_name'] = args.field_name
    if args.new_value is not None:
        params['new_value'] = args.new_value
    
    # 验证必需参数
    if args.action in ['list_fields', 'read_samples'] and not args.target_file:
        parser.error('--target_file 是必需参数')
    
    # 直接传递 params 字典
    result = handle_config_tool(params)
    print(json.dumps(result, ensure_ascii=False))
