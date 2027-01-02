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
    n56["greed-is-not-good-client"]:::receiver
    click n56 "https://github.com/disafronov/greed-is-not-good-client"
    n57["greed-is-not-good-common"]:::receiver
    click n57 "https://github.com/disafronov/greed-is-not-good-common"
    n58["greed-is-not-good-server"]:::receiver
    click n58 "https://github.com/disafronov/greed-is-not-good-server"
    n59["helm-charts"]:::receiver
    click n59 "https://github.com/disafronov/helm-charts"
    n60["home-assistant-addons"]:::receiver
    click n60 "https://github.com/disafronov/home-assistant-addons"
    n61["insister"]:::receiver
    click n61 "https://github.com/disafronov/insister"
    n62["kleidophoros"]:::receiver
    click n62 "https://github.com/disafronov/kleidophoros"
    n63["legion-wmi-power"]:::receiver
    click n63 "https://github.com/disafronov/legion-wmi-power"
    n64["local-test"]:::receiver
    click n64 "https://github.com/disafronov/local-test"
    n65["nginx-http2https-redirect"]:::receiver
    click n65 "https://github.com/disafronov/nginx-http2https-redirect"
    n66["ocs"]:::receiver
    click n66 "https://github.com/disafronov/ocs"
    n67["omniroute-hybrid-setup"]:::receiver
    click n67 "https://github.com/disafronov/omniroute-hybrid-setup"
    n68["omniroute-linux-slim"]:::receiver
    click n68 "https://github.com/disafronov/omniroute-linux-slim"
    n69["openclaw-assistant"]:::receiver
    click n69 "https://github.com/disafronov/openclaw-assistant"
    n70["openclaw-provider_opencode-decision"]:::receiver
    click n70 "https://github.com/disafronov/openclaw-provider_opencode-decision"
    n71["openclaw-runtime"]:::receiver
    click n71 "https://github.com/disafronov/openclaw-runtime"
    n72["opencode-memoir"]:::receiver
    click n72 "https://github.com/disafronov/opencode-memoir"
    n73["opencode-reconciler"]:::receiver
    click n73 "https://github.com/disafronov/opencode-reconciler"
    n74["opencode-runtime"]:::receiver
    click n74 "https://github.com/disafronov/opencode-runtime"
    n75["opencode-worker"]:::receiver
    click n75 "https://github.com/disafronov/opencode-worker"
    n76["opencode2-direnv"]:::receiver
    click n76 "https://github.com/disafronov/opencode2-direnv"
    n77["opencode2-memoir"]:::receiver
    click n77 "https://github.com/disafronov/opencode2-memoir"
    n78["pachca-file-sender"]:::receiver
    click n78 "https://github.com/disafronov/pachca-file-sender"
    n79["power-profiles-monitor"]:::receiver
    click n79 "https://github.com/disafronov/power-profiles-monitor"
    n80["power-sources-monitor"]:::receiver
    click n80 "https://github.com/disafronov/power-sources-monitor"
    n81["ptrace-ism"]:::receiver
    click n81 "https://github.com/disafronov/ptrace-ism"
    n82["python-logging-objects-with-schema"]:::receiver
    click n82 "https://github.com/disafronov/python-logging-objects-with-schema"
    n83["quickanddirty.work"]:::receiver
    click n83 "https://github.com/disafronov/quickanddirty.work"
    n84["rdiff-backup-wrapper"]:::receiver
    click n84 "https://github.com/disafronov/rdiff-backup-wrapper"
    n85["run-ansible-inventory"]:::receiver
    click n85 "https://github.com/disafronov/run-ansible-inventory"
    n86["semantic-basic-template"]:::template
    click n86 "https://github.com/disafronov/semantic-basic-template"
    n87["semantic-debian-template"]:::template
    click n87 "https://github.com/disafronov/semantic-debian-template"
    n88["semantic-docker-template"]:::template
    click n88 "https://github.com/disafronov/semantic-docker-template"
    n89["semantic-npm-template"]:::template
    click n89 "https://github.com/disafronov/semantic-npm-template"
    n90["semantic-pypi-template"]:::template
    click n90 "https://github.com/disafronov/semantic-pypi-template"
    n91["semantic-release"]:::receiver
    click n91 "https://github.com/disafronov/semantic-release"
    n92["semantic-shell-template"]:::template
    click n92 "https://github.com/disafronov/semantic-shell-template"
    n93["shell-tools"]:::receiver
    click n93 "https://github.com/disafronov/shell-tools"
    n94["simple-sandbox"]:::receiver
    click n94 "https://github.com/disafronov/simple-sandbox"
    n95["skilled"]:::receiver
    click n95 "https://github.com/disafronov/skilled"
    n96["sloths-inventory"]:::receiver
    click n96 "https://github.com/disafronov/sloths-inventory"
    n97["sopds"]:::receiver
    click n97 "https://github.com/disafronov/sopds"
    n98["ssl-refresher"]:::receiver
    click n98 "https://github.com/disafronov/ssl-refresher"
    n99["symposion-client"]:::receiver
    click n99 "https://github.com/disafronov/symposion-client"
    n100["symposion-contract"]:::receiver
    click n100 "https://github.com/disafronov/symposion-contract"
    n101["symposion-server"]:::receiver
    click n101 "https://github.com/disafronov/symposion-server"
    n102["telegram-file-sender"]:::receiver
    click n102 "https://github.com/disafronov/telegram-file-sender"
    n103["template_sync-ansible_project"]:::receiver
    click n103 "https://github.com/disafronov/template_sync-ansible_project"
    n104["template_sync-ansible_role"]:::receiver
    click n104 "https://github.com/disafronov/template_sync-ansible_role"
    n105["template_sync-basic"]:::receiver
    click n105 "https://github.com/disafronov/template_sync-basic"
    n106["template_sync-semantic-basic"]:::receiver
    click n106 "https://github.com/disafronov/template_sync-semantic-basic"
    n107["template_sync-semantic-debian"]:::receiver
    click n107 "https://github.com/disafronov/template_sync-semantic-debian"
    n108["template_sync-semantic-docker"]:::receiver
    click n108 "https://github.com/disafronov/template_sync-semantic-docker"
    n109["template_sync-semantic-npm"]:::receiver
    click n109 "https://github.com/disafronov/template_sync-semantic-npm"
    n110["template_sync-semantic-pypi"]:::receiver
    click n110 "https://github.com/disafronov/template_sync-semantic-pypi"
    n111["template_sync-semantic-shell"]:::receiver
    click n111 "https://github.com/disafronov/template_sync-semantic-shell"
    n112["template_sync-template"]:::template
    click n112 "https://github.com/disafronov/template_sync-template"
    n113["template_sync-template_sync"]:::receiver
    click n113 "https://github.com/disafronov/template_sync-template_sync"
    n114["update_list-sync"]:::receiver
    click n114 "https://github.com/disafronov/update_list-sync"
    n115["update_lists-template"]:::receiver
    click n115 "https://github.com/disafronov/update_lists-template"
    n116["upgrade-flux2-pr"]:::receiver
    click n116 "https://github.com/disafronov/upgrade-flux2-pr"
    n117["where-are-my-tools"]:::receiver
    click n117 "https://github.com/disafronov/where-are-my-tools"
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
    n33 -->|"template_sync-basic"| n59
    n33 -->|"template_sync-basic"| n60
    n33 -->|"template_sync-basic"| n66
    n33 -->|"template_sync-basic"| n83
    n33 -->|"template_sync-basic"| n86
    n86 -->|"template_sync-semantic-basic"| n5
    n86 -->|"template_sync-semantic-basic"| n29
    n86 -->|"template_sync-semantic-basic"| n49
    n86 -->|"template_sync-semantic-basic"| n50
    n86 -->|"template_sync-semantic-basic"| n51
    n86 -->|"template_sync-semantic-basic"| n55
    n86 -->|"template_sync-semantic-basic"| n57
    n86 -->|"template_sync-semantic-basic"| n64
    n86 -->|"template_sync-semantic-basic"| n67
    n86 -->|"template_sync-semantic-basic"| n69
    n86 -->|"template_sync-semantic-basic"| n75
    n86 -->|"template_sync-semantic-basic"| n81
    n86 -->|"template_sync-semantic-basic"| n85
    n86 -->|"template_sync-semantic-basic"| n87
    n86 -->|"template_sync-semantic-basic"| n88
    n86 -->|"template_sync-semantic-basic"| n89
    n86 -->|"template_sync-semantic-basic"| n90
    n86 -->|"template_sync-semantic-basic"| n92
    n86 -->|"template_sync-semantic-basic"| n94
    n86 -->|"template_sync-semantic-basic"| n100
    n86 -->|"template_sync-semantic-basic"| n112
    n86 -->|"template_sync-semantic-basic"| n115
    n86 -->|"template_sync-semantic-basic"| n116
    n87 -->|"template_sync-semantic-debian"| n34
    n87 -->|"template_sync-semantic-debian"| n63
    n88 -->|"template_sync-semantic-docker"| n43
    n88 -->|"template_sync-semantic-docker"| n44
    n88 -->|"template_sync-semantic-docker"| n45
    n88 -->|"template_sync-semantic-docker"| n53
    n88 -->|"template_sync-semantic-docker"| n54
    n88 -->|"template_sync-semantic-docker"| n56
    n88 -->|"template_sync-semantic-docker"| n58
    n88 -->|"template_sync-semantic-docker"| n61
    n88 -->|"template_sync-semantic-docker"| n62
    n88 -->|"template_sync-semantic-docker"| n65
    n88 -->|"template_sync-semantic-docker"| n68
    n88 -->|"template_sync-semantic-docker"| n71
    n88 -->|"template_sync-semantic-docker"| n73
    n88 -->|"template_sync-semantic-docker"| n74
    n88 -->|"template_sync-semantic-docker"| n78
    n88 -->|"template_sync-semantic-docker"| n91
    n88 -->|"template_sync-semantic-docker"| n95
    n88 -->|"template_sync-semantic-docker"| n96
    n88 -->|"template_sync-semantic-docker"| n97
    n88 -->|"template_sync-semantic-docker"| n99
    n88 -->|"template_sync-semantic-docker"| n101
    n88 -->|"template_sync-semantic-docker"| n102
    n89 -->|"template_sync-semantic-npm"| n70
    n89 -->|"template_sync-semantic-npm"| n72
    n89 -->|"template_sync-semantic-npm"| n76
    n89 -->|"template_sync-semantic-npm"| n77
    n90 -->|"template_sync-semantic-pypi"| n40
    n90 -->|"template_sync-semantic-pypi"| n82
    n92 -->|"template_sync-semantic-shell"| n0
    n92 -->|"template_sync-semantic-shell"| n32
    n92 -->|"template_sync-semantic-shell"| n35
    n92 -->|"template_sync-semantic-shell"| n41
    n92 -->|"template_sync-semantic-shell"| n79
    n92 -->|"template_sync-semantic-shell"| n80
    n92 -->|"template_sync-semantic-shell"| n84
    n92 -->|"template_sync-semantic-shell"| n93
    n92 -->|"template_sync-semantic-shell"| n98
    n92 -->|"template_sync-semantic-shell"| n117
    n112 -->|"template_sync"| n103
    n112 -->|"template_sync"| n104
    n112 -->|"template_sync"| n105
    n112 -->|"template_sync"| n106
    n112 -->|"template_sync"| n107
    n112 -->|"template_sync"| n108
    n112 -->|"template_sync"| n109
    n112 -->|"template_sync"| n110
    n112 -->|"template_sync"| n111
    n112 -->|"template_sync"| n113
    n112 -->|"template_sync"| n114
    classDef template fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:2px
    classDef receiver fill:#dcfce7,stroke:#16a34a,color:#166534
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
