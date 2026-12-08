# PaperShelf 构建与交付（最小集）

- `dist/` 只交付 `dist/PaperShelf.app`（CLI/MCP：`Contents/MacOS/PaperShelfCLI`）。用 `./script/build_and_run.sh --build-only`；测试/回滚在 `.build/`。
- 运行中的应用阻止替换时等其退出；失败则保留上一可用版。禁止在 `dist/` 堆「更新版」、备份或版本号目录。
- `PaperShelfCLI mcp` 的 JSON-RPC 必须用 `FileHandle.standardOutput` 即时写出，禁止 `print`（管道满缓冲会导致 initialize 超时）。回归：`IntegrationsAPI/tests/live_api.py` 与 `IntegrationsAPI/VERIFICATION.md`。
- 研读工作台以全库学习问题为入口；页面两层与路径规则由 `StudyPaths` + `Tests/PaperCoreTests/StudyTests.swift` 强制，此处不复述。
- 布局检查：`python3 script/check_agent_invariants.py`（本分支新增）。
