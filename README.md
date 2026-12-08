# Aerospace Python Environment Template

面向工程课程和数值实验的 Python 环境模板。默认只用标准库，不含私人科研代码、数据或凭据。

在仓库根目录，用 Python 3.11 或更新版本执行：

    python bootstrap.py
    python sample.py --steps 10 > decay.csv

命令可用 python3 替代 python，Windows 可用 py -3。初始化会在仓库内创建 .venv 并执行测试；不联网安装、不改全局配置，可以重复运行。更换 Python 版本后，可将旧 .venv 移走再运行。

在 Codex 中关联你自己的模板仓库。若你的 Codex 界面支持设置脚本，可在仓库根目录运行 python3 bootstrap.py；否则可作为首次任务的初始化命令。无需填写令牌或打开任务互联网访问权限。

发布门槛：真实 Codex Cloud 干净任务通过、Windows 和 Linux CI 为绿、完成公开文件与许可检查。

## 新版 Codex Cloud 实测步骤 / Verify in current Codex Cloud

新版环境说明：https://learn.chatgpt.com/docs/environments/cloud-environments#create-and-publish-an-environment

1. 在网页或桌面端新建云任务，选择 **Work in → Cloud → Select environment → Create environment**。
2. 选自己的模板仓库副本，点 **Get started**。让准备任务从仓库根目录运行 `python3 bootstrap.py`，并确认没有启用不必要的网络或凭据。
3. 检查准备报告和文件，把可访问范围设为 **Only me**，不填 Secrets 或额外的网络域名，再点 **Publish**。这会保存准备好的环境供新任务使用，不会把 GitHub 仓库公开。
4. 点 **Start a new task**。在新任务中重新执行初始化，并运行测试和示例：

       python3 verify.py

   成功时 CSV 输出包含标题 `t,value` 和 5 条数据，末行应为 `1.000000,0.367879441`。
   同一个准备任务里的成功不能代替新任务中的验证。

### English quick start

Use Python 3.11 or later. From the repository root, run:

    python bootstrap.py
    python sample.py --steps 10 > decay.csv

The bootstrap creates an isolated, pip-free `.venv`, runs the checks,
and can be rerun without downloads. Use `python3` if that is your
platform's Python command, or `py -3` with the Windows launcher.
In a saved Codex Cloud environment, prepare a clean template copy, publish
the environment, and rerun the commands in a new task before calling it verified. Use `python verify.py` for a full smoke check: it
bootstraps twice, runs the unit tests, and checks every expected CSV row from
the virtual environment. On Windows, use `py -3 verify.py` if needed.
