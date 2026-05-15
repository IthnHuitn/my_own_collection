#!/usr/bin/python

# Copyright: (c) 2024, Your Name
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Creates a text file on remote host

version_added: "1.0.0"

description: 
    - This module creates a text file on a remote host at the specified path
    - The content of the file is defined by the content parameter
    - The module is idempotent - it will only modify the file if the content differs

options:
    path:
        description: Path where the file should be created on the remote host
        required: true
        type: str
    content:
        description: Content to write to the file
        required: true
        type: str

author:
    - Your Name (@yourGitHubHandle)
'''

EXAMPLES = r'''
# Create a simple file
- name: Create a test file
  evilmc.yandex_cloud_elk.my_own_module:
    path: /tmp/test.txt
    content: "Hello, Ansible!"

# Create a file with multiple lines
- name: Create a configuration file
  evilmc.yandex_cloud_elk.my_own_module:
    path: /etc/myapp/config.txt
    content: |
      server=localhost
      port=8080
      debug=true
'''

RETURN = r'''
path:
    description: The path of the created file
    type: str
    returned: always
    sample: '/tmp/test.txt'
content:
    description: The content written to the file
    type: str
    returned: always
    sample: 'Hello, Ansible!'
changed:
    description: Whether the file was created or modified
    type: bool
    returned: always
    sample: true
'''

import os
import json
import sys
from ansible.module_utils.basic import AnsibleModule


def run_module():
    # define available arguments/parameters
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    # seed the result dict
    result = dict(
        changed=False,
        path='',
        content=''
    )

    # the AnsibleModule object
    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    # set the path and content from parameters
    path = module.params['path']
    content = module.params['content']
    
    result['path'] = path
    result['content'] = content

    # Check for check mode - read from stdin if running locally
    check_mode = module.check_mode
    
    # Also check for _ansible_check_mode in raw input for local testing
    if not check_mode:
        try:
            raw_input = sys.stdin.read()
            if raw_input:
                input_data = json.loads(raw_input)
                if input_data.get('_ansible_check_mode', False):
                    check_mode = True
            # Reset stdin position
            sys.stdin.seek(0)
        except:
            pass

    # if check mode, just return current state without making changes
    if check_mode:
        # Check if file exists and has same content
        if os.path.exists(path):
            try:
                with open(path, 'r') as f:
                    current_content = f.read()
                if current_content == content:
                    result['changed'] = False
                else:
                    result['changed'] = True
            except Exception as e:
                module.fail_json(msg=f'Failed to read file: {str(e)}', **result)
        else:
            result['changed'] = True
        module.exit_json(**result)

    # Actual execution
    try:
        # Check if file already exists and has the same content
        if os.path.exists(path):
            try:
                with open(path, 'r') as f:
                    current_content = f.read()
                if current_content == content:
                    # File exists with same content - no change needed
                    result['changed'] = False
                    module.exit_json(**result)
            except Exception as e:
                module.fail_json(msg=f'Failed to read existing file: {str(e)}', **result)
        
        # Create directory structure if it doesn't exist
        directory = os.path.dirname(path)
        if directory and not os.path.exists(directory):
            try:
                os.makedirs(directory, exist_ok=True)
            except Exception as e:
                module.fail_json(msg=f'Failed to create directory {directory}: {str(e)}', **result)
        
        # Write the content to the file
        try:
            with open(path, 'w') as f:
                f.write(content)
            result['changed'] = True
        except Exception as e:
            module.fail_json(msg=f'Failed to write to file {path}: {str(e)}', **result)
            
    except Exception as e:
        module.fail_json(msg=f'Unexpected error: {str(e)}', **result)

    # successful execution
    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()
