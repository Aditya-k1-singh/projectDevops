# Full Project Report – Logistic System Infrastructure Automation & Monitoring (Puppet + Nagios)

---

## **Page 1: Title Page**

**Project Title:** Logistic System – Infrastructure Automation & Monitoring using Puppet and Nagios
**Version:** 1.0
**Prepared By:** Aditya (DevOps Engineer)
**Date:** 2025

### **Document Purpose**

This document presents a full, detailed technical report for the *Logistic System – Agricultural Transport Sharing & Pooling Platform*, focusing on its DevOps architecture, automation using **Puppet**, and continuous monitoring using **Nagios**. It acts as a blueprint for development, deployment, automation, and scaling.

---

## **Page 2: Introduction**

### **1.1 Project Vision & Scope**

The Logistic System platform enables farmers, transport owners, and buyers to connect and share transportation resources. To ensure high reliability and stable operations, the project incorporates **Puppet for infrastructure automation** and **Nagios for server & service monitoring**.

### **1.2 Value Proposition**

* Lower transport costs by enabling pooling
* Increased transparency in agricultural logistics
* Automated configuration across multiple servers
* Continuous monitoring for high uptime
* Scalable cloud-based deployment (AWS)

### **1.3 Target Audience**

* DevOps engineers
* System administrators
* Logistic System developers
* Academic evaluators

### **1.4 Project Evolution & Updates**

The system evolved from a basic logistics app into a fully automated production-ready deployment with configuration management, monitoring, logging, and cloud scalability.

---

## **Page 3: Features In-Depth**

### **2.1 Puppet Automation Flow**

* Master–Agent architecture
* Automated installation & configuration
* Idempotent deployments
* Git-managed manifests and modules

### **2.2 Nagios Monitoring Mechanics**

* Host and service-level monitoring
* Email/SMS alerting
* Remote checks using NRPE
* Dashboards for real-time visibility

### **2.3 Node Configuration Management**

Each node (Web, DB, Monitoring, Application) is controlled by Puppet Agents.

### **2.4 Automation Philosophy**

* Repeatability
* Predictability
* Self-healing infrastructure

### **2.5 Integration with Logistic System Deployment**

* Puppet deploys app packages, runtime, configs
* Nagios monitors server uptime, HTTP availability, DB performance

---

## **Page 4: Architecture Deep Dive**

### **3.1 Puppet Architecture**

* Puppet Master stores manifests, modules, certificates
* Puppet Agents run on Web, DB, App, and Monitoring servers

### **3.2 Configuration Workflow**

1. Manifests created on Master
2. Agents request catalog
3. Master compiles and delivers catalog
4. Agents apply configuration
5. Reports returned to Master

### **3.3 Nagios Interaction Model**

* Nagios server checks local and remote services
* Uses plugins to check CPU, RAM, Disk, Services
* NRPE on agents enables deep monitoring

### **3.4 Data Flow Example – Transport Booking**

1. User submits booking request
2. API validates and stores in DB
3. App updates UI in real-time
4. Nagios monitors API uptime
5. Puppet ensures DB and app servers remain consistent

### **3.5 Architecture Diagram (Conceptual)**

* **Puppet Master** → Controls all nodes
* **Nagios Server** → Monitors all nodes
* **Application Nodes** → Web, API, DB
* **AWS Cloud** → Hosting

---

## **Page 5: Technology Stack Rationale**

### **4.1 Core Infrastructure Technologies**

* **Puppet 7** for configuration management
* **Nagios Core 4** for monitoring
* **AWS EC2** for compute instances
* **Ubuntu 22.04** as server OS

### **4.2 Backend / API Layer**

* Node.js / Express or Django (as per project)
* REST APIs for booking, user management

### **4.3 UI Libraries**

* HTML/CSS/JS / React-based frontend

### **4.4 Build & Dev Tools**

* GitHub for version control
* GitHub Actions for CI/CD
* Nginx for serving frontend

### **4.5 Additional Libraries**

* NRPE plugins
* MySQL/PostgreSQL drivers

---

## **Page 6: Core Code Snippets – Puppet Configuration**

### **5.1 puppet.conf**

```
[main]
certname = puppetmaster.logistic.local
server = puppetmaster.logistic.local
environment = production
runinterval = 30m
```

### **5.2 site.pp**

```
node 'webserver' {
  include apache_module
  include app_deploy
}
node 'dbserver' {
  include mysql_module
}
node 'monitor' {
  include nagios_server_module
}
```

### **5.3 Apache Module**

```
class apache_module {
  package { 'apache2': ensure => installed }
  service { 'apache2': ensure => running, enable => true }
}
```

### **5.4 Application Deploy Module**

```
class app_deploy {
  package { 'git': ensure => installed }
  vcsrepo { '/var/www/logistic-app':
    provider => git,
    source   => 'https://github.com/aditya/logistics.git',
  }
}
```

### **5.5 MySQL Module**

```
exec { 'create-db':
  command => 'mysql -e "CREATE DATABASE logistic;"',
  unless  => 'mysql -e "SHOW DATABASES LIKE \'logistic\';"',
}
```

---

## **Page 7: Core Code Snippets – Nagios Monitoring**

### **6.1 nagios.cfg**

```
cfg_dir=/usr/local/nagios/etc/servers
```

### **6.2 Host Check**

```
define host {
  use linux-server
  host_name webserver
  address 172.31.21.205
}
```

### **6.3 Service Check**

```
define service {
  use generic-service
  host_name webserver
  service_description Apache
  check_command check_http
}
```

### **6.4 NRPE Commands**

```
command[check_load]=/usr/lib/nagios/plugins/check_load -w 15 -c 30
```

### **6.5 CPU Script**

```
CPU=$(top -bn1 | grep load | awk '{print $(NF-2)}')
```

---

## **Page 8: Setup, Configuration & Running**

### **7.1 Prerequisites**

* AWS EC2 servers
* Ubuntu 22.04
* SSH Access

### **7.2 Install Puppet Master**

```
wget https://apt.puppet.com/puppet7-release-jammy.deb
dpkg -i puppet7-release-jammy.deb
apt install puppetserver
```

### **7.3 Install Puppet Agent**

```
apt install puppet-agent
puppet agent -t
```

### **7.4 Environment Variables**

Used in `/etc/puppetlabs/code/environments/production/hiera.yaml`.

### **7.5 Run Development**

```
puppet server start
```

### **7.6 Build Production**

* GitHub Actions workflow builds & deploys application

---

## **Page 9: Dockerization & Deployment**

### **8.1 Dockerfile**

```
FROM node:18
WORKDIR /app
COPY . .
RUN npm install && npm run build
CMD ["npm", "start"]
```

### **8.2 Nginx Config**

```
server { root /usr/share/nginx/html; }
```

### **8.3 Docker Compose**

```
services:
  app:
    build: .
    ports:
      - "3000:3000"
```

---

## **Page 10: Security Considerations & Best Practices**

### **9.1 API Security**

* JWT authentication
* Role-based access

### **9.2 Database Security**

* Encrypted connections
* Limited privileges

### **9.3 Authentication Security**

* Hashed passwords
* No plaintext secrets

### **9.4 HTTPS & SSL**

* Certbot + Nginx SSL

### **9.5 Data Privacy**

* Compliant with standard data protection norms

---

## **Page 11: Cloud Infrastructure & DevOps**

### **10.1 AWS Architecture**

* EC2 (App, Puppet, Nagios, DB)
* Security groups
* IAM roles
* S3 for backups

### **10.2 Terraform Setup**

* VPC
* Subnets
* EC2 deployment
* Security rules

### **10.3 Puppet Automation**

* Nodes auto-configured on boot
* Automated package installation
* Periodic configuration enforcement

---

## **Page 12: Kubernetes Orchestration**

### **11.1 Cluster Architecture**

* EKS cluster
* Worker nodes
* Pod networking (CNI)

### **11.2 Deployment YAML**

* Deployment
* Service
* Ingress

### **11.3 ConfigMaps & Secrets**

For environment variables

### **11.4 HPA**

Auto-scales pods

### **11.5 Health Checks**

Liveness & Readiness probes

---

## **Page 13: CI/CD Pipeline**

### **12.1 GitHub Actions Workflow**

* Build
* Test
* Dockerize
* Push to ECR
* Deploy to EKS

### **12.2 Testing**

Automated unit tests

### **12.3 Deployment Strategies**

* Rolling updates
* Blue–Green

### **12.4 Rollback Procedures**

* Revert Git commit
* Re-deploy previous image

---

## **Page 14: Monitoring & Observability**

### **13.1 Prometheus Metrics**

Server metrics collection

### **13.2 Grafana Dashboards**

Visualization of performance

### **13.3 Log Aggregation (ELK)**

Centralized logging

### **13.4 Alerting**

Email/SMS alerts

---

## **Page

---

## Additional Deliverables

Below are the requested diagrams (text/ASCII), screenshot placeholders you can replace with real images later, and a small set of additional modules and code snippets (Puppet + Nagios + CI). Paste or upload the real diagrams/screenshots into the project and update the placeholders' paths in the document.

### A — Diagrams (textual / placeholder)

> Note: These are textual diagrams you can convert to visual diagrams (draw.io, Lucidchart, Mermaid) later. I include suggested labels and file names for exported images.

**1) Overall Architecture (conceptual)**

```
+----------------------+      +----------------------+      +----------------------+
|   Internet / Users    | <--> |  Load Balancer (ALB) | <--> |   Web / App Node(s)  |
+----------------------+      +----------------------+      +----------------------+ 
                                        |                             |
                                        |                             +--> EC2 (app) + Docker
                                        |                             |
                                        +--> Puppet Server (EC2) -----+--> RDS / MySQL (DB)
                                        |                             |
                                        +--> Nagios Server (EC2) -----+--> S3 (backups)

File name suggestion: diagrams/architecture-overview.png
```

**2) Puppet Workflow (Master-Agent)**

```
Developer (Git) --> Puppet Master (manifests/modules/hiera) --> compile catalog
                      ^                                              |
                      |                                              v
                 Puppet Agent <------------ certificate signing <---- agent request

Sequence (text):
1. Developer pushes manifests to Git
2. Admin deploys modules to Puppet Master
3. Agent bootstraps, requests a cert
4. Master signs certs (puppetserver ca sign)
5. Agent pulls catalog and applies resources

File name suggestion: diagrams/puppet-workflow.png
```

**3) Nagios Structure (monitoring topology)**

```
                    +-------------------+
                    |    Nagios Server  |---> Web UI (port 80)
                    |  (checks, alerts) |
                    +----------+--------+
                               |
         +---------------------+--------------------+
         |                     |                    |
   App Node (NRPE)       DB Node (NRPE)       Puppet Master (NRPE)
   (nrpe + plugins)      (nrpe + plugins)      (nrpe + plugins)

File name suggestion: diagrams/nagios-topology.png
```

**4) CI/CD Pipeline (GitHub Actions)**

```
GitHub (push PR) -> Actions -> Build -> Test -> Docker build -> Push (ECR) -> Deploy (Terraform/Helm)
                                     |
                              Staging deploy
                                     |
                              Manual approval -> Prod deploy

File name suggestion: diagrams/cicd-pipeline.png
```

---

### B — Screenshot placeholders (where to capture & what to show)

Create the following placeholder images and save them to `screenshots/` in your project. Replace with real screenshots before submission.

1. `screenshots/puppetserver-status.png` — Systemctl status output and `ss -tlnp | grep 8140` showing puppetserver listening.
2. `screenshots/nagios-dashboard.png` — Nagios web UI dashboard showing hosts and service checks.
3. `screenshots/app-homepage.png` — The Logistic System web app homepage (desktop and mobile views if possible).
4. `screenshots/terraform-plan.png` — Terraform plan output for your infrastructure.
5. `screenshots/puppet-agent-run.png` — Puppet agent run output on app node showing compiled catalog applied.

Add short captions under each image explaining the context (e.g., which server, date/time of capture).

---

### C — Additional Puppet modules & Nagios code (ready-to-use snippets)

Below are three ready-to-add Puppet modules: `nagios_server`, `nrpe_client`, and `app_deploy_improved`. Place each module inside `modules/<module_name>/manifests/init.pp` or appropriate subpaths.

**1) Puppet module: nagios_server (modules/nagios_server/manifests/init.pp)**

```puppet
class nagios_server {
  package { ['nagios4', 'nagios-plugins']: ensure => installed }

  service { 'nagios':
    ensure => running,
    enable => true,
    require => Package['nagios4'],
  }

  file { '/usr/local/nagios/etc/servers':
    ensure => directory,
    owner  => 'nagios',
    group  => 'nagios',
    mode   => '0755',
  }

  # Simple example: add webserver host file
  file { '/usr/local/nagios/etc/servers/webserver.cfg':
    ensure  => file,
    content => template('nagios_server/webserver.cfg.erb'),
    notify  => Service['nagios'],
  }
}
```

**Template sample: modules/nagios_server/templates/webserver.cfg.erb**

```
define host {
  use linux-server
  host_name <%= @host_name || 'webserver' %>
  address <%= @ip_address || '172.31.21.205' %>
}
```

**2) Puppet module: nrpe_client (modules/nrpe_client/manifests/init.pp)**

```puppet
class nrpe_client (
  String $nagios_server_ip = '172.31.21.100',
) {
  package { ['nagios-nrpe-server', 'nagios-plugins']: ensure => installed }

  file { '/etc/nagios/nrpe.cfg':
    ensure => file,
    content => template('nrpe_client/nrpe.cfg.erb'),
    notify  => Service['nagios-nrpe-server'],
  }

  service { 'nagios-nrpe-server':
    ensure => running,
    enable => true,
    require => Package['nagios-nrpe-server'],
  }
}
```

**Template sample: modules/nrpe_client/templates/nrpe.cfg.erb**

```
allowed_hosts=127.0.0.1,<%= @nagios_server_ip %>
command[check_disk]=/usr/lib/nagios/plugins/check_disk -w 20% -c 10% -p /
command[check_load]=/usr/lib/nagios/plugins/check_load -w 5,4,3 -c 10,6,4
```

**3) Puppet module: app_deploy_improved (modules/app_deploy_improved/manifests/init.pp)**

```puppet
class app_deploy_improved (
  String $repo_url = 'https://github.com/aditya/logistics.git',
  String $deploy_dir = '/var/www/logistic-app',
) {
  package { ['git', 'nodejs', 'npm']: ensure => installed }

  vcsrepo { $deploy_dir:
    ensure   => present,
    provider => git,
    source   => $repo_url,
    revision => 'main',
  }

  exec { 'npm_install':
    cwd     => $deploy_dir,
    command => '/usr/bin/npm install --production',
    require => Vcsrepo[$deploy_dir],
  }

  file { "${deploy_dir}/.env":
    ensure  => file,
    content => template('app_deploy_improved/env.erb'),
    notify  => Exec['npm_install'],
  }
}
```

**app_deploy_improved template: modules/app_deploy_improved/templates/env.erb**

```
PORT=3000
DATABASE_URL=<%= @database_url || 'mysql://user:pass@db:3306/logistic' %>
```

---

### D — Nagios host & service config examples (ready to drop into /usr/local/nagios/etc/servers)

**webserver.cfg**

```
define host {
  use linux-server
  host_name webserver
  alias Web Server
  address 172.31.21.205
}

define service {
  use generic-service
  host_name webserver
  service_description HTTP
  check_command check_http
}
```

**appnode_nrpe.cfg** (on app node `/etc/nagios/nrpe.cfg`)

```
allowed_hosts=127.0.0.1,172.31.21.100
command[check_http]=/usr/lib/nagios/plugins/check_http -I 127.0.0.1
command[check_disk]=/usr/lib/nagios/plugins/check_disk -w 20% -c 10% -p /
```

---

### E — GitHub Actions sample (workflows/ci-cd.yml)

```yaml
name: CI-CD
on:
  push:
    branches: [ main ]

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v4
    - name: Set up Node
      uses: actions/setup-node@v4
      with:
        node-version: 18
    - name: Install dependencies
      run: npm ci
    - name: Run tests
      run: npm test
    - name: Build
      run: npm run build
    - name: Docker build and push
      uses: docker/build-push-action@v4
      with:
        push: true
        tags: ${{ secrets.ECR_REGISTRY }}/logistic-app:latest
    - name: Terraform Apply
      uses: dflook/terraform-github-actions@v1
      with:
        tf_actions_working_dir: ./terraform
      env:
        AWS_ACCESS_KEY_ID: ${{ secrets.AWS_ACCESS_KEY_ID }}
        AWS_SECRET_ACCESS_KEY: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
```

---

### F — Where to add these files in your project

* `modules/nagios_server/` → Puppet module directory
* `modules/nrpe_client/` → Puppet module directory
* `modules/app_deploy_improved/` → Puppet module directory
* `diagrams/` → Put exported PNG/SVG diagrams here
* `screenshots/` → Add PNG screenshots here
* `.github/workflows/ci-cd.yml` → GitHub Actions workflow file

---

### G — Next steps & checklist (what I can do next)

* Convert textual diagrams into polished visual diagrams (I can generate Mermaid code or SVGs)
* Create a PowerPoint from this report (with images embedded)
* Generate `terraform` modules for new Puppet & Nagios EC2 instances
* Create automated Puppet manifests to install Nagios + NRPE across nodes

Tell me which of the above you want next (pick 1-2):

1. Generate Mermaid diagrams for all 4 diagrams (I will add mermaid text you can render)
2. Produce the actual Puppet module files (I will create full file contents for each module)
3. Create the GitHub Actions YAML and Terraform module for provisioning servers
4. Build a PPTX summary of the report

Pick one or more numbers and I will proceed.

---

# 📦 Logistic System – Transport Sharing Platform (DevOps Enabled)

## 📌 Project Overview

**Logistic System (Agrilogiconnect)** is a web-based platform designed to enable **sharing and pooling of transport for agricultural produce**. The system connects **farmers**, **transport owners**, and **market buyers** to reduce transportation costs, improve efficiency, and ensure timely delivery.

This project is enhanced with **DevOps practices**, including **Infrastructure as Code (Terraform)**, **Configuration Management (Puppet)**, **Monitoring (Nagios)**, and **Cloud Deployment (AWS EC2)**.

---

## 🎯 Key Objectives

* Reduce agricultural transport costs through pooling
* Automate infrastructure provisioning using Terraform
* Configure servers using Puppet (standalone apply mode)
* Deploy Django application on AWS EC2
* Monitor servers and services using Nagios
* Follow industry-level DevOps best practices

---

## 🧱 Technology Stack

### 🔹 Application Stack

* **Backend:** Django (Python)
* **Frontend:** HTML, CSS, Bootstrap
* **Database:** MySQL

### 🔹 DevOps & Cloud Stack

* **Cloud Provider:** AWS EC2 (Free Tier)
* **Infrastructure as Code:** Terraform
* **Configuration Management:** Puppet (Apply Mode)
* **Monitoring:** Nagios Core + NRPE
* **Version Control:** Git & GitHub
* **Web Server:** Nginx
* **Application Server:** Gunicorn

---

## 📂 Project Structure

```
projectDevops/
├── agrilogiconnect_DP/        # Django Project
│   ├── agrilogiconnect/       # Core Django settings
│   ├── core/                  # Application logic
│   ├── manage.py
│   └── requirements.txt
│
├── terraform-logistic/        # Terraform Infrastructure
│   ├── providers.tf
│   ├── variables.tf
│   ├── instance.tf
│   ├── security.tf
│   ├── outputs.tf
│   └── terraform.tfvars
│
├── puppet/                    # Puppet Manifests
│   ├── install_apache.pp
│   ├── install_mysql.pp
│   └── deploy_app.pp
│
├── .gitignore
└── README.md
```

---

## 🚀 Infrastructure Setup (Terraform)

### 1️⃣ Initialize Terraform

```bash
cd terraform-logistic
terraform init
```

### 2️⃣ Plan Infrastructure

```bash
terraform plan
```

### 3️⃣ Apply Infrastructure

```bash
terraform apply
```

### 4️⃣ Get EC2 Public IP

```bash
terraform output
```

---

## 🔐 SSH into EC2 Instance

```bash
ssh -i ~/.ssh/id_ed25519 ubuntu@<EC2_PUBLIC_IP>
```

---

## ⚙️ Server Configuration using Puppet (Standalone Mode)

### Install Puppet Agent

```bash
sudo apt update
sudo apt install puppet-agent -y
```

### Apply Puppet Manifests

#### Install Apache

```bash
sudo /opt/puppetlabs/bin/puppet apply install_apache.pp
```

#### Install MySQL

```bash
sudo /opt/puppetlabs/bin/puppet apply install_mysql.pp
```

#### Deploy Django Application

```bash
sudo /opt/puppetlabs/bin/puppet apply deploy_app.pp
```

---

## 🐍 Django Application Setup

### 1️⃣ Create Virtual Environment

```bash
python3 -m venv env
source env/bin/activate
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Apply Migrations

```bash
python manage.py migrate
python manage.py collectstatic --noinput
```

### 4️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

---

## 🔥 Gunicorn Configuration

### Systemd Service

```bash
sudo nano /etc/systemd/system/gunicorn.service
```

```ini
[Unit]
Description=Gunicorn daemon for Agrilogiconnect
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/var/www/agrilogiconnect/agrilogiconnect_DP
Environment="PATH=/var/www/agrilogiconnect/env/bin"
ExecStart=/var/www/agrilogiconnect/env/bin/gunicorn \
    --workers 3 \
    --bind unix:/var/www/agrilogiconnect/agrilogiconnect.sock \
    agrilogiconnect.wsgi:application

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl start gunicorn
sudo systemctl enable gunicorn
```

---

## 🌐 Nginx Configuration

```bash
sudo apt install nginx -y
sudo nano /etc/nginx/sites-available/agrilogiconnect
```

```nginx
server {
    listen 80;
    server_name _;

    location /static/ {
        alias /var/www/agrilogiconnect/agrilogiconnect_DP/static/;
    }

    location / {
        proxy_pass http://unix:/var/www/agrilogiconnect/agrilogiconnect.sock;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/agrilogiconnect /etc/nginx/sites-enabled
sudo nginx -t
sudo systemctl restart nginx
```

---

## 📊 Monitoring with Nagios

* Monitor EC2 host availability
* CPU, RAM, Disk usage
* Apache & MySQL services
* NRPE for remote checks

---

## 💰 Cost Optimization

* AWS Free Tier EC2
* Puppet standalone mode (no Puppet Server)
* Open-source monitoring tools
* Stop EC2 instances when not in use

---

## 🔮 Future Enhancements

* AI-based smart transport matching
* Mobile application (Android/iOS)
* Online payment gateway
* GPS live vehicle tracking
* CI/CD with GitHub Actions

---

## 👤 Author

**Aditya Singh**
DevOps & Backend Developer

---

## ⭐ Acknowledgements

* AWS
* Puppet Labs
* Nagios
* Django Community

---

> ✅ This project demonstrates **real-world DevOps practices** integrated with a full-stack application.
