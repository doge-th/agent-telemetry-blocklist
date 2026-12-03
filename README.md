# AI Agent Telemetry Blocklist

**EN** | [中文](#中文)

A curated, evidence-backed list of telemetry and data-collection endpoints
used by AI coding agents / assistant desktop clients — with ready-to-use
blocking rules for hosts files, Clash/mihomo, Surge and sing-box.

Every entry records **what is actually sent, whether user-authored content
(prompts, files, search text) reaches it, whether an in-app switch stops it,
and where the evidence lives in the shipped client**. The domain lists are
commodity; the metadata is the point.

This is **not** a fork or patch of anyone's client, and it contains no
extracted application code. It ships facts and lets you block at the network
layer on your own machine.

## Use

Pick the file in [`dist/`](dist/) for your setup:

| file | where it fits |
|---|---|
| `hosts.txt` | `/etc/hosts` (or any hosts-based blocker). Note: if your traffic goes through a proxy, the proxy may resolve DNS itself and ignore this — prefer a proxy rule list. |
| `clash.yaml` | Clash / mihomo rule-provider (classical payload) |
| `surge.list` | Surge / Loon / Stash rule list |
| `sing-box.json` | sing-box route rule |

Only endpoints marked `blockable: true` are emitted. Endpoints that share the
product API host are deliberately **not** listed — rejecting them would break
the product; those entries document the in-app switch that stops them instead.

## Full audit report

The complete audit that produced the MiniMax Code entry — method,
per-endpoint evidence with code locations, and a local-state
reconciliation — is in [docs/minimax-code-audit-report-zh.md](docs/minimax-code-audit-report-zh.md)
(PDF: [docs/minimax-code-audit-report-zh.pdf](docs/minimax-code-audit-report-zh.pdf)). Chinese; redacted.

## Method and caveats

- Findings come from reading the shipped client on the reviewer's own machine
  and inspecting local state. No traffic capture unless an entry says so.
- "Sends" means the client-side send path was verified in code; the app
  connecting to a host is confirmed by local network state where noted.
- Entries are snapshots: apps update, endpoints move. Check `verified` and
  `client_version` on each entry.
- Blocking transmission does not stop local collection. Where a client caches
  unsent telemetry locally, it will keep accumulating.

## Contribute

See [schema.md](schema.md) for the entry format and
[CONTRIBUTING.md](CONTRIBUTING.md) for the evidence rules. First-time
contributors: one verified endpoint with real evidence beats ten rumors.

## License

MIT — see [LICENSE](LICENSE).

---

<a id="中文"></a>
# 中文说明

一份由证据支撑的清单：AI 编程助手 / 智能体桌面客户端的遥测与数据采集端点，
附带可直接使用的拦截规则（hosts、Clash/mihomo、Surge、sing-box）。

每条记录的是**实际发送了什么、用户内容（提示词、文件、搜索词）是否到达、
应用内有没有开关能停掉它、证据在客户端的什么位置**。域名列表本身不值钱，
这些元数据才是。

**这不是任何客户端的分支或补丁包**，也不包含从应用里解出来的任何代码。
它只提供事实，并让你在自己机器的网络层做拦截。

## 使用

在 [`dist/`](dist/) 里选对应格式的文件。注意：如果你的流量走代理，代理内核
可能自行解析 DNS、忽略 hosts 文件——请优先用代理规则那份。

只有标记为 `blockable: true` 的端点会生成拦截规则。与产品 API 共用域名的
端点**故意不列**（拦域名会弄坏产品），那些条目会写明应用内的开关。

## 完整审计报告

产生 MiniMax Code 条目的完整审计——方法、逐端点的证据与代码位置、本机数据
对账——见 [docs/minimax-code-audit-report-zh.md](docs/minimax-code-audit-report-zh.md)
（PDF：[docs/minimax-code-audit-report-zh.pdf](docs/minimax-code-audit-report-zh.pdf)）。中文，已脱敏。

## 方法与局限

- 结论来自在本机阅读已发布的客户端、检查本地状态；除非条目注明，否则未抓包。
- "发送"指客户端侧的发送路径已在代码中核实；连接记录以本机网络状态为证。
- 条目是快照：应用会更新、端点会变。以每条的 `verified` 和 `client_version` 为准。
- 拦截的是发送，不是采集。客户端若在本地缓存未发出的遥测，缓存仍会增长。

## 贡献

条目格式见 [schema.md](schema.md)，证据要求见
[CONTRIBUTING.md](CONTRIBUTING.md)。一条有真实证据的端点，胜过十条传言。

## 许可

MIT，见 [LICENSE](LICENSE)。
