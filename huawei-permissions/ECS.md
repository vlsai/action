## ECS

来源：/Users/sailv/IdeaProjects/actions/pdf/ECS.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| ecs:cloudServers:createServers | POST /v1.1/{project_id}/cloudservers | ecs:cloudServers:createServers | vpc:publicIps:create<br>vpc:publicIps:update |
| ecs:cloudServers:createServers | POST /v1/{project_id}/cloudservers | ecs:cloudServers:createServers | vpc:publicIps:create<br>vpc:publicIps:update |
| ecs:cloudServers:deleteServers | POST /v1/{project_id}/cloudservers/delete | ecs:cloudServers:deleteServers |  |
| ecs:cloudServers:list | GET /v1/{project_id}/cloudservers/detail | ecs:cloudServers:list |  |
| ecs:cloudServers:showServer | GET /v1/{project_id}/cloudservers/{server_id} | ecs:cloudServers:showServer |  |
| ecs:cloudServers:updateServer | PUT /v1/{project_id}/cloudservers/{server_id} | ecs:cloudServers:updateServer |  |
| ecs:servers:list | GET /v2.1/{project_id}/servers/detail | ecs:servers:list | ecs:servers:get<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:securityGroups:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:ports:get<br>vpc:routers:get |
| ecs:servers:list | GET /v2.1/{project_id}/servers | ecs:servers:list | ecs:servers:get<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:securityGroups:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:ports:get<br>vpc:routers:get |
| ecs:servers:get | GET /v2.1/{project_id}/servers/{server_id} | ecs:servers:get | ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:securityGroups:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:ports:get<br>vpc:routers:get |
| ecs:servers:create | POST /v2.1/{project_id}/servers<br>POST /v2.1/{project_id}/os-volumes_boot | ecs:servers:create | ecs:servers:get<br>ecs:serverInterfaces:use<br>ecs:serverInterfaces:get<br>ecs:flavors:get<br>ecs:securityGroups:use<br>evs:volumes:list<br>evs:volumes:get<br>evs:volumes:create<br>evs:volumes:attach<br>evs:volumes:manage<br>vpc:securityGroups:get<br>vpc:networks:get<br>vpc:networks:update<br>vpc:subnets:get<br>vpc:subnets:update<br>vpc:ports:create<br>vpc:ports:update<br>vpc:ports:get |
| ecs:servers:delete | DELETE /v2.1/{project_id}/servers/{server_id} | ecs:servers:delete |  |
| ecs:servers:update | PUT /v2.1/{project_id}/servers/{server_id} | ecs:servers:update | ecs:servers:get |
| ecs:cloudServers:changeOS | POST /v2/{project_id}/cloudservers/{server_id}/changeos | ecs:cloudServers:changeOS |  |
| ecs:cloudServers:changeOS | POST /v1/{project_id}/cloudservers/{server_id}/changeos | ecs:cloudServers:changeOS |  |
| ecs:cloudServers:rebuild | POST /v2/{project_id}/cloudservers/{server_id}/reinstallos | ecs:cloudServers:rebuild |  |
| ecs:cloudServers:rebuild | POST /v1/{project_id}/cloudservers/{server_id}/reinstallos | ecs:cloudServers:rebuild |  |
| ecs:cloudServers:resize | POST /v1.1/{project_id}/cloudservers/{server_id}/resize | ecs:cloudServers:resize |  |
| ecs:cloudServers:resize | POST /v1/{project_id}/cloudservers/{server_id}/resize | ecs:cloudServers:resize |  |
| ecs:cloudServers:setAutoTerminateTime | POST /v1/{project_id}/cloudservers/{server_id}/actions/update-auto-terminate-time | ecs:cloudServers:setAutoTerminateTime |  |
| ecs:cloudServers:migrate | POST /v1/{project_id}/cloudservers/{server_id}/migrate | ecs:cloudServers:migrate |  |
| ecs:servers:start | POST /v2.1/{project_id}/servers/{server_id}/action | ecs:servers:start | ecs:servers:list |
| ecs:servers:stop | POST /v2.1/{project_id}/servers/{server_id}/action | ecs:servers:stop | ecs:servers:list<br>ecs:servers:get |
| ecs:servers:reboot | POST /v2.1/{project_id}/servers/{server_id}/action | ecs:servers:reboot | ecs:servers:list<br>ecs:servers:get |
| ecs:servers:resize | POST /v2.1/{project_id}/servers/{server_id}/action | ecs:servers:resize | ecs:servers:list<br>ecs:servers:get<br>ecs:flavors:get<br>ims:images:get<br>evs:volumes:list<br>evs:volumes:create<br>evs:volumes:get<br>evs:volumes:attach<br>evs:volumes:detach<br>evs:volumes:manage<br>vpc:ports:get<br>vpc:ports:update<br>vpc:ports:create<br>vpc:ports:delete |
| ecs:servers:lock | POST /v2.1/{project_id}/servers/{server_id}/action | ecs:servers:lock | ecs:servers:list<br>ecs:servers:get |
| ecs:servers:unlock | POST /v2.1/{project_id}/servers/{server_id}/action | ecs:servers:unlock | ecs:servers:list<br>ecs:servers:get |
| ecs:cloudServers:triggerCrashDump | POST /v1/{project_id}/cloudservers/{server_id}/actions/trigger-crash-dump | ecs:cloudServers:triggerCrashDump |  |
| ecs:cloudServers:stop | POST /v1/{project_id}/cloudservers/action | ecs:cloudServers:stop |  |
| ecs:cloudServers:reboot | POST /v1/{project_id}/cloudservers/action | ecs:cloudServers:reboot |  |
| ecs:cloudServers:start | POST /v1/{project_id}/cloudservers/action | ecs:cloudServers:start |  |
| ecs:cloudServers:batchUpdateServersName | PUT /v1/{project_id}/cloudservers/server-name | ecs:cloudServers:batchUpdateServersName |  |
| ecs:cloudServers:attachSharedVolume | POST /v1/{project_id}/batchaction/attachvolumes/{volume_id} | ecs:cloudServers:attachSharedVolume | evs:volumes:use |
| ecs:networks:list | GET /v2.1/{project_id}/os-networks | ecs:networks:list | vpc:networks:get |
| ecs:servers:createImage | POST /v2.1/{project_id}/servers/{server_id}/action | ecs:servers:createImage | ecs:servers:list<br>evs:volumes:get<br>evs:snapshots:create<br>ims:images:create<br>ims:images:get<br>ims:images:list<br>ims:images:update<br>ims:images:delete<br>ims:quotas:get |
| ecs:securityGroups:use | POST /v2.1/{project_id}/os-security-groups | ecs:securityGroups:use | ecs:servers:get<br>ecs:servers:list<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:securityGroups:delete<br>vpc:securityGroups:update<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:routers:get<br>vpc:ports:get<br>vpc:ports:update |
| ecs:securityGroups:use | DELETE /v2.1/{project_id}/os-security-groups/{security_group_id} | ecs:securityGroups:use | ecs:servers:get<br>ecs:servers:list<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:securityGroups:delete<br>vpc:securityGroups:update<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:routers:get<br>vpc:ports:get<br>vpc:ports:update |
| ecs:securityGroups:use | GET /v2.1/{project_id}/os-security-groups/{security_group_id} | ecs:securityGroups:use | ecs:servers:get<br>ecs:servers:list<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:securityGroups:delete<br>vpc:securityGroups:update<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:routers:get<br>vpc:ports:get<br>vpc:ports:update |
| ecs:securityGroups:use | GET /v2.1/{project_id}/os-security-groups | ecs:securityGroups:use | ecs:servers:get<br>ecs:servers:list<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:securityGroups:delete<br>vpc:securityGroups:update<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:routers:get<br>vpc:ports:get<br>vpc:ports:update |
| ecs:securityGroups:use | POST /v2.1/{project_id}/os-security-group-rules | ecs:securityGroups:use | ecs:servers:get<br>ecs:servers:list<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:securityGroups:delete<br>vpc:securityGroups:update<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:routers:get<br>vpc:ports:get<br>vpc:ports:update |
| ecs:securityGroups:use | DELETE /v2.1/{project_id}/os-security-group-rules/{security_group_rule_id} | ecs:securityGroups:use | ecs:servers:get<br>ecs:servers:list<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:securityGroups:delete<br>vpc:securityGroups:update<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:routers:get<br>vpc:ports:get<br>vpc:ports:update |
| ecs:securityGroups:use | PUT /v2.1/{project_id}/os-security-groups/{security_group_id} | ecs:securityGroups:use | ecs:servers:get<br>ecs:servers:list<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:securityGroups:delete<br>vpc:securityGroups:update<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:routers:get<br>vpc:ports:get<br>vpc:ports:update |
| ecs:securityGroups:use | GET /v2.1/{project_id}/servers/{server_id}/os-security-groups | ecs:securityGroups:use | ecs:servers:get<br>ecs:servers:list<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:securityGroups:delete<br>vpc:securityGroups:update<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:routers:get<br>vpc:ports:get<br>vpc:ports:update |
| ecs:securityGroups:use | POST /v2.1/{project_id}/servers/{server_id}/action | ecs:securityGroups:use | ecs:servers:get<br>ecs:servers:list<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:securityGroups:delete<br>vpc:securityGroups:update<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:routers:get<br>vpc:ports:get<br>vpc:ports:update |
| ecs:securityGroups:use | POST /v2.1/{project_id}/servers/{server_id}/action | ecs:securityGroups:use | ecs:servers:get<br>ecs:servers:list<br>ecs:serverVolumes:use<br>ecs:diskConfigs:use<br>ecs:serverKeypairs:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:securityGroups:delete<br>vpc:securityGroups:update<br>vpc:securityGroupRules:get<br>vpc:networks:get<br>vpc:subnets:get<br>vpc:routers:get<br>vpc:ports:get<br>vpc:ports:update |
| ecs:cloudServerFlavors:get | GET /v1/{project_id}/cloudservers/flavors | ecs:cloudServerFlavors:get |  |
| ecs:cloudServers:list | GET /v1/{project_id}/cloudservers/resize_flavors | ecs:cloudServers:list |  |
| ecs:flavors:get | GET /v2.1/{project_id}/flavors/{flavors_id}/os-extra_specs | ecs:flavors:get |  |
| ecs:cloudServerNics:update | PUT /v1/{project_id}/cloudservers/nics/{nic_id} | ecs:cloudServerNics:update |  |
| ecs:cloudServerNics:delete | POST /v1/{project_id}/cloudservers/{server_id}/nics/delete | ecs:cloudServerNics:delete |  |
| ecs:cloudServers:addNics | POST /v1/{project_id}/cloudservers/{server_id}/nics | ecs:cloudServers:addNics |  |
| ecs:cloudServers:listServerInterfaces | GET /v1/{project_id}/cloudservers/{server_id}/os-interface | ecs:cloudServers:listServerInterfaces |  |
| ecs:cloudServers:changeVpc | POST /v1/{project_id}/cloudservers/{server_id}/changevpc | ecs:cloudServers:changeVpc |  |
| ecs:cloudServers:changeNetworkInterface | POST /v1/{project_id}/cloudservers/{server_id}/os-interface/{port_id}/change-network-interface | ecs:cloudServers:changeNetworkInterface |  |
| ecs:serverInterfaces:use | POST /v2.1/{project_id}/servers/{server_id}/os-interface | ecs:serverInterfaces:use | ecs:servers:get<br>ecs:serverInterfaces:get<br>vpc:networks:get<br>vpc:networks:create<br>vpc:networks:update<br>vpc:subnets:get<br>vpc:subnets:create<br>vpc:subnets:update<br>vpc:ports:create<br>vpc:ports:delete<br>vpc:ports:update<br>vpc:ports:get<br>vpc:routers:get<br>vpc:routers:update |
| ecs:serverInterfaces:use | DELETE /v2.1/{project_id}/servers/{server_id}/os-interface/{id} | ecs:serverInterfaces:use | ecs:servers:get<br>ecs:serverInterfaces:get<br>vpc:networks:get<br>vpc:networks:create<br>vpc:networks:update<br>vpc:subnets:get<br>vpc:subnets:create<br>vpc:subnets:update<br>vpc:ports:create<br>vpc:ports:delete<br>vpc:ports:update<br>vpc:ports:get<br>vpc:routers:get<br>vpc:routers:update |
| ecs:serverInterfaces:get | GET /v2.1/{project_id}/servers/{server_id}/os-interface | ecs:serverInterfaces:get | vpc:ports:get |
| ecs:serverInterfaces:get | GET /v2.1/{project_id}/servers/{server_id}/os-interface/{id} | ecs:serverInterfaces:get | vpc:ports:get |
| ecs:cloudServers:detachVolume | DELETE /v1/{project_id}/cloudservers/{server_id}/detachvolume/{volume_id} | ecs:cloudServers:detachVolume |  |
| ecs:cloudServers:attach | POST /v1/{project_id}/cloudservers/{server_id}/attachvolume | ecs:cloudServers:attach | evs:volumes:use |
| ecs:cloudServers:listServerBlockDevices | GET /v1/{project_id}/cloudservers/{server_id}/block_device | ecs:cloudServers:listServerBlockDevices |  |
| ecs:cloudServers:listServerVolumeAttachments | GET /v1/{project_id}/cloudservers/{server_id}/os-volume_attachments | ecs:cloudServers:listServerVolumeAttachments |  |
| ecs:cloudServers:showServerBlockDevice | GET /v1/{project_id}/cloudservers/{server_id}/block_device/{volume_id} | ecs:cloudServers:showServerBlockDevice |  |
| ecs:serverVolumeAttachments:create | POST /v2.1/{project_id}/servers/{server_id}/os-volume_attachments | ecs:serverVolumeAttachments:create | ecs:servers:get<br>ecs:flavors:get<br>ecs:serverVolumes:use<br>evs:volumes:list<br>evs:volumes:get<br>evs:volumes:update<br>evs:volumes:attach<br>evs:volumes:manage |
| ecs:serverVolumeAttachments:delete | DELETE /v2.1/{project_id}/servers/{server_id}/os-volume_attachments/{volume_id} | ecs:serverVolumeAttachments:delete | ecs:serverVolumes:use<br>evs:volumes:list<br>evs:volumes:get<br>evs:volumes:update<br>evs:volumes:detach<br>evs:volumes:manage |
| ecs:serverVolumeAttachments:list | GET /v2.1/{project_id}/servers/{server_id}/os-volume_attachments | ecs:serverVolumeAttachments:list | ecs:serverVolumes:use<br>ecs:servers:get |
| ecs:serverVolumeAttachments:get | GET /v2.1/{project_id}/servers/{server_id}/os-volume_attachments/{volume_id} | ecs:serverVolumeAttachments:get | ecs:serverVolumes:use |
| ecs:serverVolumes:use | POST /v2.1/{project_id}/os-volumes | ecs:serverVolumes:use | evs:volumes:create<br>evs:volumes:get<br>evs:volumes:delete<br>evs:volumes:list |
| ecs:serverVolumes:use | DELETE /v2.1/{project_id}/os-volumes/{volume_id} | ecs:serverVolumes:use | evs:volumes:create<br>evs:volumes:get<br>evs:volumes:delete<br>evs:volumes:list |
| ecs:serverVolumes:use | GET /v2.1/{project_id}/os-volumes/{volume_id} | ecs:serverVolumes:use | evs:volumes:create<br>evs:volumes:get<br>evs:volumes:delete<br>evs:volumes:list |
| ecs:serverVolumes:use | GET /v2.1/{project_id}/os-volumes | ecs:serverVolumes:use | evs:volumes:create<br>evs:volumes:get<br>evs:volumes:delete<br>evs:volumes:list |
| ecs:serverVolumes:use | GET /v2.1/{project_id}/os-volumes/detail | ecs:serverVolumes:use | evs:volumes:create<br>evs:volumes:get<br>evs:volumes:delete<br>evs:volumes:list |
| ecs:servers:listMetadata | GET /v2.1/{project_id}/servers/{server_id}/metadata | ecs:servers:listMetadata |  |
| ecs:servers:getMetadata | GET /v2.1/{project_id}/servers/{server_id}/metadata/{key} | ecs:servers:getMetadata | ecs:servers:get |
| ecs:servers:setMetadata | DELETE /v2.1/{project_id}/servers/{server_id}/metadata/{key} | ecs:servers:setMetadata | ecs:servers:get |
| ecs:servers:setMetadata | PUT /v2.1/{project_id}/servers/{server_id}/metadata/{key} | ecs:servers:setMetadata | ecs:servers:get |
| ecs:servers:setMetadata | POST /v2.1/{project_id}/servers/{server_id}/metadata | ecs:servers:setMetadata | ecs:servers:get |
| ecs:servers:setMetadata | PUT /v2.1/{project_id}/servers/{server_id}/metadata | ecs:servers:setMetadata | ecs:servers:get |
| ecs:cloudServers:updateMetadata | POST /v1/{project_id}/cloudservers/{server_id}/metadata | ecs:cloudServers:updateMetadata |  |
| ecs:cloudServers:deleteMetadata | DELETE /v1/{project_id}/cloudservers/{server_id}/metadata/{key} | ecs:cloudServers:deleteMetadata |  |
| ecs:cloudServerQuotas:get | GET /v1/{project_id}/cloudservers/limits | ecs:cloudServerQuotas:get |  |
| ecs:quotas:get | GET /v2.1/{project_id}/os-quota-sets/{project_id}?user_id={user_id} | ecs:quotas:get |  |
| ecs:quotas:get | GET /v2.1/{project_id}/os-quota-sets/{project_id}/defaults | ecs:quotas:get |  |
| ecs:serverKeypairs:create | POST /v2.1/{project_id}/os-keypairs | ecs:serverKeypairs:create |  |
| ecs:serverKeypairs:get | GET /v2.1/{project_id}/os-keypairs/{keypair_name} | ecs:serverKeypairs:get |  |
| ecs:serverKeypairs:list | GET /v2.1/{project_id}/os-keypairs | ecs:serverKeypairs:list |  |
| ecs:serverKeypairs:delete | DELETE /v2.1/{project_id}/os-keypairs/{keypair_name} | ecs:serverKeypairs:delete |  |
| ecs:cloudServers:resetServerPwd | PUT /v1/{project_id}/cloudservers/{server_id}/os-reset-password | ecs:cloudServers:resetServerPwd |  |
| ecs:cloudServers:showResetPasswordFlag | GET /v1/{project_id}/cloudservers/{server_id}/os-resetpwd-flag | ecs:cloudServers:showResetPasswordFlag |  |
| ecs:cloudServers:showServerPassword | GET /v1/{project_id}/cloudservers/{server_id}/os-server-password | ecs:cloudServers:showServerPassword |  |
| ecs:cloudServers:deletePassword | DELETE /v1/{project_id}/cloudservers/{server_id}/os-server-password | ecs:cloudServers:deletePassword |  |
| ecs:serverPasswords:manage | GET /v2.1/{project_id}/servers/{server_id}/os-server-password | ecs:serverPasswords:manage |  |
| ecs:serverPasswords:manage | DELETE /v2.1/{project_id}/servers/{server_id}/os-server-password | ecs:serverPasswords:manage |  |
| ecs:serverFloatingIps:use | POST /v2.1/{project_id}/os-floating-ips | ecs:serverFloatingIps:use | vpc:floatingIps:get<br>vpc:publicIps:create<br>vpc:floatingIps:update<br>vpc:ports:get |
| ecs:serverFloatingIps:use | GET /v2.1/{project_id}/os-floating-ips | ecs:serverFloatingIps:use | vpc:floatingIps:get<br>vpc:ports:get |
| ecs:serverFloatingIps:use | GET /v2.1/{project_id}/os-floating-ips/{floating_ip_id} | ecs:serverFloatingIps:use | vpc:floatingIps:get<br>vpc:ports:get |
| ecs:serverFloatingIps:use | DELETE /v2.1/{project_id}/os-floating-ips/{floating_ip_id} | ecs:serverFloatingIps:use | vpc:floatingIps:get<br>vpc:publicIps:delete<br>vpc:floatingIps:update<br>vpc:ports:get |
| ecs:cloudServers:deleteServerGroup | DELETE /v1/{project_id}/cloudservers/os-server-groups/{server_group_id} | ecs:cloudServers:deleteServerGroup |  |
| ecs:cloudServers:createServerGroup | POST /v1{project_id}/cloudservers/os-server-groups | ecs:cloudServers:createServerGroup |  |
| ecs:cloudServers:addServerGroupMember | POST /v1/{project_id}/cloudservers/os-server-groups/{server_group_id}/action | ecs:cloudServers:addServerGroupMember |  |
| ecs:cloudServers:deleteServerGroupMember | POST /v1/{project_id}/cloudservers/os-server-groups/{server_group_id}/action | ecs:cloudServers:deleteServerGroupMember |  |
| ecs:cloudServers:list | GET /v1/{project_id}/cloudservers/os-server-groups | ecs:cloudServers:list |  |
| ecs:cloudServers:showServerGroup | GET /v1/{project_id}/cloudservers/os-server-groups/{server_group_id} | ecs:cloudServers:showServerGroup |  |
| ecs:serverGroups:manage | POST /v2.1/{project_id}/os-server-groups | ecs:serverGroups:manage |  |
| ecs:serverGroups:manage | GET /v2.1/{project_id}/os-server-groups | ecs:serverGroups:manage |  |
| ecs:serverGroups:manage | GET /v2.1/{project_id}/os-server-groups/{server_group_id} | ecs:serverGroups:manage |  |
| ecs:serverGroups:manage | DELETE /v2.1/{project_id}/os-server-groups/{server_group_id} | ecs:serverGroups:manage |  |
| ecs:servers:createConsole | POST /v2.1/{project_id}/servers/{server_id}/remote-consoles | ecs:servers:createConsole | ecs:servers:get |
| ecs:cloudServers:vnc | POST /v1/{project_id}/cloudservers/{server_id}/remote_console | ecs:cloudServers:vnc |  |
| ecs:cloudServers:list | GET /v1/{project_id}/availability-zones | ecs:cloudServers:list |  |
| ecs:cloudServers:batchSetServerTags | POST /v1/{project_id}/cloudservers/{server_id}/tags/action | ecs:cloudServers:batchSetServerTags |  |
| ecs:cloudServers:list | POST /v1/{project_id}/cloudservers/resource_instances/action | ecs:cloudServers:list |  |
| ecs:cloudServers:list | GET /v1/{project_id}/cloudservers/tags | ecs:cloudServers:list |  |
| ecs:cloudServers:showServerTags | GET /v1/{project_id}/cloudservers/{server_id}/tags | ecs:cloudServers:showServerTags |  |
| ecs:servers:getTags | GET /v1/{project_id}/servers/{server_id}/tags | ecs:servers:getTags | ecs:servers:get |
| ecs:servers:getTags | GET /v2.1/{project_id}/servers/{server_id}/tags | ecs:servers:getTags | ecs:servers:get |
| ecs:servers:setTags | PUT /v2.1/{project_id}/servers/{server_id}/tags/{tag} | ecs:servers:setTags | ecs:servers:get |
| ecs:servers:setTags | PUT /v2.1/{project_id}/servers/{server_id}/tags | ecs:servers:setTags | ecs:servers:get |
| ecs:servers:setTags | DELETE /v2.1/{project_id}/servers/{server_id}/tags/{tag} | ecs:servers:setTags | ecs:servers:get |
| ecs:servers:getTags | GET /v2.1/{project_id}/servers/{server_id}/tags/{tag} | ecs:servers:getTags | ecs:servers:get |
| ecs:servers:setTags | DELETE /v2.1/{project_id}/servers/{server_id}/tags | ecs:servers:setTags | ecs:servers:get |
| ecs:cloudServerFpgaImages:create | POST /v2/{project_id}/cloudservers/fpga_image | ecs:cloudServerFpgaImages:create |  |
| ecs:cloudServerFpgaImages:getRelations | GET /v1/{project_id}/cloudservers/fpga_image/associations{?image_id,fpga_image_id,page,size} | ecs:cloudServerFpgaImages:getRelations |  |
| ecs:cloudServerFpgaImags:unrelate | DELETE /v1/{project_id}/cloudservers/fpga_image/{fpga_image_id}/association | ecs:cloudServerFpgaImags:unrelate |  |
| ecs:cloudServerFpgaImages:list | GET /v1/{project_id}/cloudservers/fpga_image/detail | ecs:cloudServerFpgaImages:list |  |
| ecs:cloudServerFpgaImages:delete | DELETE /v1/{project_id}/cloudservers/fpga_image/{fpga_image_id} | ecs:cloudServerFpgaImages:delete |  |
| ecs:cloudServerFpgaImages:relate | POST /v1/{project_id}/cloudservers/fpga_image/{fpga_image_id}/association | ecs:cloudServerFpgaImages:relate |  |
| ecs:cloudServerFpgaImages:register | POST /v1/{project_id}/cloudservers/fpga_image | ecs:cloudServerFpgaImages:register |  |
