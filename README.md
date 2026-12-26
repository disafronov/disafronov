# Hi there 👋

My name is Dmitrii Safronov.

I build systems that survive their creators.

Repositories are artifacts. The interesting part is the topology between them.

## Engineering principles

- Contracts must be explicit and enforceable. Configuration is part of the system contract.
- Operational behavior must be observable. Observability is architecture, not tooling. Responsibility belongs to every team.
- Portability is a system property. A setup that only works from one laptop is not finished.
- Application instances should not rely on local state. State minimization beats state synchronization.
- Invalid configuration must fail at startup, not after someone starts debugging production.

## Systems and tooling by theme

- [Python: Logging objects with schema (library)](https://github.com/disafronov/python-logging-objects-with-schema)
- [ETL: prometheus2clickhouse](https://github.com/disafronov/etl-prometheus2clickhouse)
- [AI tools](https://github.com/disafronov?tab=repositories&q=ai&type=source)
- [Flux2 tools](https://github.com/disafronov?tab=repositories&q=flux2&type=source)
- [Helm charts](https://github.com/disafronov/helm-charts)
- [Ansible roles](https://github.com/disafronov?tab=repositories&q=ansible_role&type=source)
- [Ansible templates](https://github.com/disafronov?tab=repositories&q=ansible&type=template)
- [Docker tools](https://github.com/disafronov?tab=repositories&q=docker&type=source)
- [Dummy apps](https://github.com/disafronov?tab=repositories&q=dummy&type=source)
- [GitHub Actions](https://github.com/disafronov?tab=repositories&q=GitHub+Action&type=source)
- [Home Assistant](https://github.com/disafronov?tab=repositories&q=home-assistant&type=source)
- [Forks](https://github.com/disafronov?tab=repositories&type=fork) | [Archived](https://github.com/disafronov?tab=repositories&type=archived)

### Template propagation

To avoid maintaining shared workflows and configurations separately across repositories, changes are propagated through a hierarchy of versioned templates.

Dedicated public synchronizers handle propagation, shown as edge labels below. The graph is generated from their published configurations, with one vertex per repository.

<!-- TEMPLATE-GRAPH:START -->
```mermaid
flowchart LR
    n0["android-tv-debloater"]:::receiver
    click n0 "https://github.com/disafronov/android-tv-debloater"
    n1["ansible_project-docker_services"]:::receiver
    click n1 "https://github.com/disafronov/ansible_project-docker_services"
    n2["ansible_project-gitlab_omnibus"]:::receiver
    click n2 "https://github.com/disafronov/ansible_project-gitlab_omnibus"
    n3["ansible_project-gitlab_runner"]:::receiver
    click n3 "https://github.com/disafronov/ansible_project-gitlab_runner"
    n4["ansible_project-k3s"]:::receiver
    click n4 "https://github.com/disafronov/ansible_project-k3s"
    n5["ansible_project-template"]:::template
    click n5 "https://github.com/disafronov/ansible_project-template"
    n6["ansible_project-vps"]:::receiver
    click n6 "https://github.com/disafronov/ansible_project-vps"
    n7["ansible_project-workstation"]:::receiver
    click n7 "https://github.com/disafronov/ansible_project-workstation"
    n8["ansible_role-dnsmasq"]:::receiver
    click n8 "https://github.com/disafronov/ansible_role-dnsmasq"
    n9["ansible_role-docker"]:::receiver
    click n9 "https://github.com/disafronov/ansible_role-docker"
    n10["ansible_role-docker_clean"]:::receiver
    click n10 "https://github.com/disafronov/ansible_role-docker_clean"
    n11["ansible_role-docker_compose_service"]:::receiver
    click n11 "https://github.com/disafronov/ansible_role-docker_compose_service"
    n12["ansible_role-docker_extra_service"]:::receiver
    click n12 "https://github.com/disafronov/ansible_role-docker_extra_service"
    n13["ansible_role-essential"]:::receiver
    click n13 "https://github.com/disafronov/ansible_role-essential"
    n14["ansible_role-fail2ban"]:::receiver
    click n14 "https://github.com/disafronov/ansible_role-fail2ban"
    n15["ansible_role-firewalld"]:::receiver
    click n15 "https://github.com/disafronov/ansible_role-firewalld"
    n16["ansible_role-flux2_sops_age"]:::receiver
    click n16 "https://github.com/disafronov/ansible_role-flux2_sops_age"
    n17["ansible_role-gitlab_omnibus"]:::receiver
    click n17 "https://github.com/disafronov/ansible_role-gitlab_omnibus"
    n18["ansible_role-gzip2pigz"]:::receiver
    click n18 "https://github.com/disafronov/ansible_role-gzip2pigz"
    n19["ansible_role-iperf3_server"]:::receiver
    click n19 "https://github.com/disafronov/ansible_role-iperf3_server"
    n20["ansible_role-keepalived_k3s"]:::receiver
    click n20 "https://github.com/disafronov/ansible_role-keepalived_k3s"
    n21["ansible_role-nginx"]:::receiver
    click n21 "https://github.com/disafronov/ansible_role-nginx"
    n22["ansible_role-nginx_stream"]:::receiver
    click n22 "https://github.com/disafronov/ansible_role-nginx_stream"
    n23["ansible_role-openvpn_server"]:::receiver
    click n23 "https://github.com/disafronov/ansible_role-openvpn_server"
    n24["ansible_role-proxmox_ve_no_subscription"]:::receiver
    click n24 "https://github.com/disafronov/ansible_role-proxmox_ve_no_subscription"
    n25["ansible_role-rsyncd"]:::receiver
    click n25 "https://github.com/disafronov/ansible_role-rsyncd"
    n26["ansible_role-ssl_refresher"]:::receiver
    click n26 "https://github.com/disafronov/ansible_role-ssl_refresher"
    n27["ansible_role-systemd_journald"]:::receiver
    click n27 "https://github.com/disafronov/ansible_role-systemd_journald"
    n28["ansible_role-systemd_resolved"]:::receiver
    click n28 "https://github.com/disafronov/ansible_role-systemd_resolved"
    n29["ansible_role-template"]:::template
    click n29 "https://github.com/disafronov/ansible_role-template"
    n30["ansible_role-unattended_upgrades"]:::receiver
    click n30 "https://github.com/disafronov/ansible_role-unattended_upgrades"
    n31["ansible_role-wireguard"]:::receiver
    click n31 "https://github.com/disafronov/ansible_role-wireguard"
    n32["asdf-bootstrap"]:::receiver
    click n32 "https://github.com/disafronov/asdf-bootstrap"
    n33["basic-template"]:::template
    click n33 "https://github.com/disafronov/basic-template"
    n34["cinnamon-scaling-2x"]:::receiver
    click n34 "https://github.com/disafronov/cinnamon-scaling-2x"
    n35["colima-system"]:::receiver
    click n35 "https://github.com/disafronov/colima-system"
    n36["cv_en"]:::receiver
    click n36 "https://github.com/disafronov/cv_en"
    n37["cv_ru"]:::receiver
    click n37 "https://github.com/disafronov/cv_ru"
    n38["disafronov"]:::receiver
    click n38 "https://github.com/disafronov/disafronov"
    n39["disafronov.github.io"]:::receiver
    click n39 "https://github.com/disafronov/disafronov.github.io"
    n40["django-telegram-q2"]:::receiver
    click n40 "https://github.com/disafronov/django-telegram-q2"
    n41["docker-compose_macos-loader"]:::receiver
    click n41 "https://github.com/disafronov/docker-compose_macos-loader"
    n42["dotfiles"]:::receiver
    click n42 "https://github.com/disafronov/dotfiles"
    n43["dummy-backend"]:::receiver
    click n43 "https://github.com/disafronov/dummy-backend"
    n44["dummy-frontend"]:::receiver
    click n44 "https://github.com/disafronov/dummy-frontend"
    n45["etl-prometheus2clickhouse"]:::receiver
    click n45 "https://github.com/disafronov/etl-prometheus2clickhouse"
    n46["flux2-infrastructure"]:::receiver
    click n46 "https://github.com/disafronov/flux2-infrastructure"
    n47["flux2-infrastructure-monitoring"]:::receiver
    click n47 "https://github.com/disafronov/flux2-infrastructure-monitoring"
    n48["flux2-tenant-dummy-apps"]:::receiver
    click n48 "https://github.com/disafronov/flux2-tenant-dummy-apps"
    n49["get-ansible-changed-inventories"]:::receiver
    click n49 "https://github.com/disafronov/get-ansible-changed-inventories"
    n50["get-flux2-directories"]:::receiver
    click n50 "https://github.com/disafronov/get-flux2-directories"
    n51["git-release-updater"]:::receiver
    click n51 "https://github.com/disafronov/git-release-updater"
    n52["github-backup_ubuntu-gnome-remix"]:::receiver
    click n52 "https://github.com/disafronov/github-backup_ubuntu-gnome-remix"
    n53["github-invitations-reconciler"]:::receiver
    click n53 "https://github.com/disafronov/github-invitations-reconciler"
    n54["godot-ci"]:::receiver
    click n54 "https://github.com/disafronov/godot-ci"
    n55["greed-is-not-good"]:::receiver
    click n55 "https://github.com/disafronov/greed-is-not-good"
    n56["helm-charts"]:::receiver
    click n56 "https://github.com/disafronov/helm-charts"
    n57["home-assistant-addons"]:::receiver
    click n57 "https://github.com/disafronov/home-assistant-addons"
    n58["insister"]:::receiver
    click n58 "https://github.com/disafronov/insister"
    n59["kleidophoros"]:::receiver
    click n59 "https://github.com/disafronov/kleidophoros"
    n60["legion-wmi-power"]:::receiver
    click n60 "https://github.com/disafronov/legion-wmi-power"
    n61["local-test"]:::receiver
    click n61 "https://github.com/disafronov/local-test"
    n62["nginx-http2https-redirect"]:::receiver
    click n62 "https://github.com/disafronov/nginx-http2https-redirect"
    n63["ocs"]:::receiver
    click n63 "https://github.com/disafronov/ocs"
    n64["omniroute-hybrid-setup"]:::receiver
    click n64 "https://github.com/disafronov/omniroute-hybrid-setup"
    n65["omniroute-linux-slim"]:::receiver
    click n65 "https://github.com/disafronov/omniroute-linux-slim"
    n66["openclaw-assistant"]:::receiver
    click n66 "https://github.com/disafronov/openclaw-assistant"
    n67["openclaw-provider_opencode-decision"]:::receiver
    click n67 "https://github.com/disafronov/openclaw-provider_opencode-decision"
    n68["openclaw-runtime"]:::receiver
    click n68 "https://github.com/disafronov/openclaw-runtime"
    n69["opencode-memoir"]:::receiver
    click n69 "https://github.com/disafronov/opencode-memoir"
    n70["opencode-reconciler"]:::receiver
    click n70 "https://github.com/disafronov/opencode-reconciler"
    n71["opencode-runtime"]:::receiver
    click n71 "https://github.com/disafronov/opencode-runtime"
    n72["opencode-worker"]:::receiver
    click n72 "https://github.com/disafronov/opencode-worker"
    n73["opencode2-direnv"]:::receiver
    click n73 "https://github.com/disafronov/opencode2-direnv"
    n74["opencode2-memoir"]:::receiver
    click n74 "https://github.com/disafronov/opencode2-memoir"
    n75["pachca-file-sender"]:::receiver
    click n75 "https://github.com/disafronov/pachca-file-sender"
    n76["power-profiles-monitor"]:::receiver
    click n76 "https://github.com/disafronov/power-profiles-monitor"
    n77["power-sources-monitor"]:::receiver
    click n77 "https://github.com/disafronov/power-sources-monitor"
    n78["ptrace-ism"]:::receiver
    click n78 "https://github.com/disafronov/ptrace-ism"
    n79["python-logging-objects-with-schema"]:::receiver
    click n79 "https://github.com/disafronov/python-logging-objects-with-schema"
    n80["quickanddirty.work"]:::receiver
    click n80 "https://github.com/disafronov/quickanddirty.work"
    n81["rdiff-backup-wrapper"]:::receiver
    click n81 "https://github.com/disafronov/rdiff-backup-wrapper"
    n82["run-ansible-inventory"]:::receiver
    click n82 "https://github.com/disafronov/run-ansible-inventory"
    n83["semantic-basic-template"]:::template
    click n83 "https://github.com/disafronov/semantic-basic-template"
    n84["semantic-debian-template"]:::template
    click n84 "https://github.com/disafronov/semantic-debian-template"
    n85["semantic-docker-template"]:::template
    click n85 "https://github.com/disafronov/semantic-docker-template"
    n86["semantic-npm-template"]:::template
    click n86 "https://github.com/disafronov/semantic-npm-template"
    n87["semantic-pypi-template"]:::template
    click n87 "https://github.com/disafronov/semantic-pypi-template"
    n88["semantic-release"]:::receiver
    click n88 "https://github.com/disafronov/semantic-release"
    n89["semantic-shell-template"]:::template
    click n89 "https://github.com/disafronov/semantic-shell-template"
    n90["shell-tools"]:::receiver
    click n90 "https://github.com/disafronov/shell-tools"
    n91["simple-sandbox"]:::receiver
    click n91 "https://github.com/disafronov/simple-sandbox"
    n92["skilled"]:::receiver
    click n92 "https://github.com/disafronov/skilled"
    n93["sloths-inventory"]:::receiver
    click n93 "https://github.com/disafronov/sloths-inventory"
    n94["sopds"]:::receiver
    click n94 "https://github.com/disafronov/sopds"
    n95["ssl-refresher"]:::receiver
    click n95 "https://github.com/disafronov/ssl-refresher"
    n96["telegram-file-sender"]:::receiver
    click n96 "https://github.com/disafronov/telegram-file-sender"
    n97["template_sync-ansible_project"]:::receiver
    click n97 "https://github.com/disafronov/template_sync-ansible_project"
    n98["template_sync-ansible_role"]:::receiver
    click n98 "https://github.com/disafronov/template_sync-ansible_role"
    n99["template_sync-basic"]:::receiver
    click n99 "https://github.com/disafronov/template_sync-basic"
    n100["template_sync-semantic-basic"]:::receiver
    click n100 "https://github.com/disafronov/template_sync-semantic-basic"
    n101["template_sync-semantic-debian"]:::receiver
    click n101 "https://github.com/disafronov/template_sync-semantic-debian"
    n102["template_sync-semantic-docker"]:::receiver
    click n102 "https://github.com/disafronov/template_sync-semantic-docker"
    n103["template_sync-semantic-npm"]:::receiver
    click n103 "https://github.com/disafronov/template_sync-semantic-npm"
    n104["template_sync-semantic-shell"]:::receiver
    click n104 "https://github.com/disafronov/template_sync-semantic-shell"
    n105["template_sync-template"]:::template
    click n105 "https://github.com/disafronov/template_sync-template"
    n106["template_sync-template_sync"]:::receiver
    click n106 "https://github.com/disafronov/template_sync-template_sync"
    n107["update_list-sync"]:::receiver
    click n107 "https://github.com/disafronov/update_list-sync"
    n108["update_lists"]:::receiver
    click n108 "https://github.com/disafronov/update_lists"
    n109["update_lists-template"]:::template
    click n109 "https://github.com/disafronov/update_lists-template"
    n110["upgrade-flux2-pr"]:::receiver
    click n110 "https://github.com/disafronov/upgrade-flux2-pr"
    n111["where-are-my-tools"]:::receiver
    click n111 "https://github.com/disafronov/where-are-my-tools"
    n5 -->|"template_sync-ansible_project"| n1
    n5 -->|"template_sync-ansible_project"| n2
    n5 -->|"template_sync-ansible_project"| n3
    n5 -->|"template_sync-ansible_project"| n4
    n5 -->|"template_sync-ansible_project"| n6
    n5 -->|"template_sync-ansible_project"| n7
    n29 -->|"template_sync-ansible_role"| n8
    n29 -->|"template_sync-ansible_role"| n9
    n29 -->|"template_sync-ansible_role"| n10
    n29 -->|"template_sync-ansible_role"| n11
    n29 -->|"template_sync-ansible_role"| n12
    n29 -->|"template_sync-ansible_role"| n13
    n29 -->|"template_sync-ansible_role"| n14
    n29 -->|"template_sync-ansible_role"| n15
    n29 -->|"template_sync-ansible_role"| n16
    n29 -->|"template_sync-ansible_role"| n17
    n29 -->|"template_sync-ansible_role"| n18
    n29 -->|"template_sync-ansible_role"| n19
    n29 -->|"template_sync-ansible_role"| n20
    n29 -->|"template_sync-ansible_role"| n21
    n29 -->|"template_sync-ansible_role"| n22
    n29 -->|"template_sync-ansible_role"| n23
    n29 -->|"template_sync-ansible_role"| n24
    n29 -->|"template_sync-ansible_role"| n25
    n29 -->|"template_sync-ansible_role"| n26
    n29 -->|"template_sync-ansible_role"| n27
    n29 -->|"template_sync-ansible_role"| n28
    n29 -->|"template_sync-ansible_role"| n30
    n29 -->|"template_sync-ansible_role"| n31
    n33 -->|"template_sync-basic"| n36
    n33 -->|"template_sync-basic"| n37
    n33 -->|"template_sync-basic"| n38
    n33 -->|"template_sync-basic"| n39
    n33 -->|"template_sync-basic"| n42
    n33 -->|"template_sync-basic"| n46
    n33 -->|"template_sync-basic"| n47
    n33 -->|"template_sync-basic"| n48
    n33 -->|"template_sync-basic"| n52
    n33 -->|"template_sync-basic"| n56
    n33 -->|"template_sync-basic"| n57
    n33 -->|"template_sync-basic"| n63
    n33 -->|"template_sync-basic"| n80
    n33 -->|"template_sync-basic"| n83
    n83 -->|"template_sync-semantic-basic"| n5
    n83 -->|"template_sync-semantic-basic"| n29
    n83 -->|"template_sync-semantic-basic"| n40
    n83 -->|"template_sync-semantic-basic"| n49
    n83 -->|"template_sync-semantic-basic"| n50
    n83 -->|"template_sync-semantic-basic"| n51
    n83 -->|"template_sync-semantic-basic"| n55
    n83 -->|"template_sync-semantic-basic"| n61
    n83 -->|"template_sync-semantic-basic"| n64
    n83 -->|"template_sync-semantic-basic"| n66
    n83 -->|"template_sync-semantic-basic"| n72
    n83 -->|"template_sync-semantic-basic"| n78
    n83 -->|"template_sync-semantic-basic"| n79
    n83 -->|"template_sync-semantic-basic"| n82
    n83 -->|"template_sync-semantic-basic"| n84
    n83 -->|"template_sync-semantic-basic"| n85
    n83 -->|"template_sync-semantic-basic"| n86
    n83 -->|"template_sync-semantic-basic"| n87
    n83 -->|"template_sync-semantic-basic"| n89
    n83 -->|"template_sync-semantic-basic"| n91
    n83 -->|"template_sync-semantic-basic"| n105
    n83 -->|"template_sync-semantic-basic"| n109
    n83 -->|"template_sync-semantic-basic"| n110
    n84 -->|"template_sync-semantic-debian"| n34
    n84 -->|"template_sync-semantic-debian"| n60
    n85 -->|"template_sync-semantic-docker"| n43
    n85 -->|"template_sync-semantic-docker"| n44
    n85 -->|"template_sync-semantic-docker"| n45
    n85 -->|"template_sync-semantic-docker"| n53
    n85 -->|"template_sync-semantic-docker"| n54
    n85 -->|"template_sync-semantic-docker"| n58
    n85 -->|"template_sync-semantic-docker"| n59
    n85 -->|"template_sync-semantic-docker"| n62
    n85 -->|"template_sync-semantic-docker"| n65
    n85 -->|"template_sync-semantic-docker"| n68
    n85 -->|"template_sync-semantic-docker"| n70
    n85 -->|"template_sync-semantic-docker"| n71
    n85 -->|"template_sync-semantic-docker"| n75
    n85 -->|"template_sync-semantic-docker"| n88
    n85 -->|"template_sync-semantic-docker"| n92
    n85 -->|"template_sync-semantic-docker"| n93
    n85 -->|"template_sync-semantic-docker"| n94
    n85 -->|"template_sync-semantic-docker"| n96
    n86 -->|"template_sync-semantic-npm"| n67
    n86 -->|"template_sync-semantic-npm"| n69
    n86 -->|"template_sync-semantic-npm"| n73
    n86 -->|"template_sync-semantic-npm"| n74
    n87 -->|"template_sync-semantic-pypi"| n40
    n87 -->|"template_sync-semantic-pypi"| n79
    n89 -->|"template_sync-semantic-shell"| n0
    n89 -->|"template_sync-semantic-shell"| n32
    n89 -->|"template_sync-semantic-shell"| n35
    n89 -->|"template_sync-semantic-shell"| n41
    n89 -->|"template_sync-semantic-shell"| n76
    n89 -->|"template_sync-semantic-shell"| n77
    n89 -->|"template_sync-semantic-shell"| n81
    n89 -->|"template_sync-semantic-shell"| n90
    n89 -->|"template_sync-semantic-shell"| n95
    n89 -->|"template_sync-semantic-shell"| n111
    n105 -->|"template_sync"| n97
    n105 -->|"template_sync"| n98
    n105 -->|"template_sync"| n99
    n105 -->|"template_sync"| n100
    n105 -->|"template_sync"| n101
    n105 -->|"template_sync"| n102
    n105 -->|"template_sync"| n103
    n105 -->|"template_sync"| n104
    n105 -->|"template_sync"| n106
    n105 -->|"template_sync"| n107
    n109 -->|"update_list-sync"| n108
    classDef template fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef receiver fill:#f3f4f6,stroke:#9ca3af,color:#111827
```
<!-- TEMPLATE-GRAPH:END -->

## Latest [blog](https://cyberbrain.cc) posts
<!-- BLOG-POST-LIST:START -->
- [A working workaround isn’t always a good workaround](https://cyberbrain.cc/2026/10/14/A-working-workaround-isnt-always-a-good-workaround.html)
- [Настройка доступа к Ingress нескольких кластеров Kubernetes, находящихся в сети за NAT](https://cyberbrain.cc/2023/12/14/%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0-%D0%B4%D0%BE%D1%81%D1%82%D1%83%D0%BF%D0%B0-%D0%BA-ingress-%D0%BD%D0%B5%D1%81%D0%BA%D0%BE%D0%BB%D1%8C%D0%BA%D0%B8%D1%85-%D0%BA%D0%BB%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%BE%D0%B2-kubernetes-%D0%BD%D0%B0%D1%85%D0%BE%D0%B4%D1%8F%D1%89%D0%B8%D1%85%D1%81%D1%8F-%D0%B2-%D1%81%D0%B5%D1%82%D0%B8-%D0%B7%D0%B0-nat.html)
- [Проходные выключатели без проводов](https://cyberbrain.cc/2022/01/17/prohodnye-vyklyuchateli-bez-provodov.html)
- [Моё приложение для Android прошло государственную регистрацию](https://cyberbrain.cc/2021/06/10/moyo-prilozhenie-dlya-android-proshlo-gosudarstvennuyu-registraciyu.html)
- [Как отключить отображение системных пользователей на экране входа в систему &lpar;LightDM&rpar;](https://cyberbrain.cc/2020/08/04/kak-otklyu-chit-otobrazhenie-sistemnyh-polzovatelej-na-jekrane-vhoda-v-sistemu-lightdm.html)
<!-- BLOG-POST-LIST:END -->
