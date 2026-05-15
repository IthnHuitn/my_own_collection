# Yandex Cloud ELK Collection

Collection for managing Yandex Cloud ELK infrastructure with custom modules.

## Modules

### my_own_module
Creates text files on remote hosts.

**Parameters:**
- `path` (required): Path where the file should be created on the remote host
- `content` (required): Content to write to the file

**Features:**
- Idempotent operation
- Supports check mode
- Creates parent directories if needed

**Examples:**
```yaml
- name: Create a test file
  evilmc.yandex_cloud_elk.my_own_module:
    path: /tmp/test.txt
    content: "Hello, Ansible!"

- name: Create a configuration file
  evilmc.yandex_cloud_elk.my_own_module:
    path: /etc/myapp/config.txt
    content: |
      server=localhost
      port=8080
      debug=true
```

## Roles

### file_creator
Role that uses my_own_module to create files.

**Default variables:**
- `file_path`: `/tmp/default_file.txt`
- `file_content`: `"Default content created by file_creator role"`

**Examples:**
```yaml
# With custom parameters
- name: Use file_creator role
  hosts: localhost
  collections:
    - evilmc.yandex_cloud_elk
  roles:
    - role: file_creator
      file_path: "/tmp/custom_file.txt"
      file_content: "Custom content"

# With default parameters
- name: Use file_creator role with defaults
  hosts: localhost
  collections:
    - evilmc.yandex_cloud_elk
  roles:
    - file_creator
```

## Installation

```bash
# From local archive
ansible-galaxy collection install evilmc-yandex_cloud_elk-1.0.0.tar.gz

# From GitHub
ansible-galaxy collection install git+https://github.com/IthnHuitn/my_own_collection.git#/evilmc/yandex_cloud_elk
```

## Requirements

- Ansible 2.9 or higher
- Python 3.x

## License

GPL-3.0-or-later

## Author

Your Name (@yourGitHubHandle)

## Version History

- 1.0.0: Initial release with my_own_module and file_creator role