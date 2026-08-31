package "nginx" do
  action :install
end

user "sre-admin" do
  comment "SRE Administrative User"
  shell "/bin/bash"
  action :create
end

directory "/app" do
  recursive true
  action :create
end

directory "/app/logs" do
  recursive true
  action :create
end

file "/etc/ntp.conf" do
  content "server pool.ntp.org"
  action :create
end

file "/opt/application_version.txt" do
  content "2.5.0"
  action :create
end
