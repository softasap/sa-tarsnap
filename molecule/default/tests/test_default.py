import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_tarsnap_binary(host):
    # repo installs land in /usr/bin, source installs in /usr/local/bin
    assert (host.file('/usr/bin/tarsnap').exists
            or host.file('/usr/local/bin/tarsnap').exists)


def test_tarsnap_config(host):
    assert host.file('/usr/local/etc/tarsnap.conf').exists
