try:
    from .path_tool import get_abs_path
except ImportError:
    from path_tool import get_abs_path
try:
    from .logger_handler import logger
except ImportError:
    from logger_handler import logger
try:
    from .config_handler import prompts_conf
except ImportError:
    from config_handler import prompts_conf

def load_system_prompts():
    try:
        system_prompt_path=get_abs_path(prompts_conf["main_prompt_path"])
    except:
        logger.error(f"[load_system_prompts]在yaml配置项中没有main_prompt_path配置项")

    try:
        with open(system_prompt_path,'r',encoding="utf-8") as f:
            system_prompt=f.read()
            return system_prompt
    except Exception as e:
        logger.error(f"[load_system_prompts]读取{system_prompt_path}失败，错误信息：{e}")
        raise e

def load_rag_prompts():
    try:
        rag_prompt_path=get_abs_path(prompts_conf["rag_summarize_prompt_path"])
    except:
        logger.error(f"[load_rag_prompts]在yaml配置项中没有rag_summarize_prompt_path配置项")

    try:
        with open(rag_prompt_path,'r',encoding="utf-8") as f:
            rag_prompt=f.read()
            return rag_prompt
    except Exception as e:
        logger.error(f"[load_rag_prompts]读取{rag_prompt_path}失败，错误信息：{e}")
        raise e

def load_report_prompts():
    try:
        report_prompt_path=get_abs_path(prompts_conf["report_prompt_path"])
    except:
        logger.error(f"[load_report_prompts]在yaml配置项中没有report_prompt_path配置项")

    try:
        with open(report_prompt_path,'r',encoding="utf-8") as f:
            report_prompt=f.read()
            return report_prompt        
    except Exception as e:
        logger.error(f"[load_report_prompts]读取{report_prompt_path}失败，错误信息：{e}")
        raise e

if __name__=='__main__':
    print(load_report_prompts())
