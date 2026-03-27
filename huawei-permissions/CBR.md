## CBR

来源：/Users/sailv/IdeaProjects/actions/pdf/CBR.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| cbr:vaults:changeChargeMode | POST /v3/{project_id}/vaults/change-charge-mode | cbr:vaults:changeChargeMode |  |
| cbr:tasks:list | GET /v3/{project_id}/operation-logs | cbr:tasks:list |  |
| cbr:tasks:get | GET /v3/{project_id}/operation-logs/{operation_log_id} | cbr:tasks:get |  |
| cbr:member:create | POST /v3/{project_id}/backups/{backup_id}/members | cbr:member:create |  |
| cbr:member:update | PUT /v3/{project_id}/backups/{backup_id}/members/{member_id} | cbr:member:update |  |
| cbr:member:get | GET /v3/{project_id}/backups/{backup_id}/members/{member_id} | cbr:member:get |  |
| cbr:member:list | GET /v3/{project_id}/backups/{backup_id}/members | cbr:member:list |  |
| cbr:member:delete | DELETE /v3/{project_id}/backups/{backup_id}/members/{member_id} | cbr:member:delete |  |
| cbr:vaults:showCheckpoint | GET /v3/{project_id}/checkpoints/{checkpoint_id} | cbr:vaults:showCheckpoint |  |
| cbr:vaults:showSummary | GET /v3/{project_id}/vaults/summary | cbr:vaults:showSummary |  |
| cbr:vaults:replicate | POST /v3/{project_id}/checkpoints/replicate | cbr:vaults:replicate |  |
| cbr:vaults:backup | POST /v3/{project_id}/checkpoints | cbr:vaults:backup | ecs:cloudServers:listServersDetails<br>evs:volumes:list |
| cbr:vaults:sync | POST /v3/{project_id}/checkpoints/sync | cbr:vaults:sync |  |
| cbr:vaults:create | POST /v3/{project_id}/vaults | cbr:vaults:create | ecs:cloudServers:listServersDetails<br>evs:volumes:list |
| cbr:vaults:create | POST /v3/{project_id}/vaults/order | cbr:vaults:create | ecs:cloudServers:listServersDetails<br>evs:volumes:list |
| cbr:vaults:get | GET /v3/{project_id}/vaults/{vault_id} | cbr:vaults:get |  |
| cbr:vaults:list | GET /v3/{project_id}/vaults | cbr:vaults:list |  |
| cbr:vaults:update | PUT /v3/{project_id}/vaults/{vault_id} | cbr:vaults:update |  |
| cbr:vaults:update | PUT /v3/{project_id}/vaults/batch-update | cbr:vaults:update |  |
| cbr:vaults:delete | DELETE /v3/{project_id}/vaults/{vault_id} | cbr:vaults:delete |  |
| cbr:vaults:removeResources | POST /v3/{project_id}/vaults/{vault_id}/removeresources | cbr:vaults:removeResources |  |
| cbr:vaults:addResources | POST /v3/{project_id}/vaults/{vault_id}/addresources | cbr:vaults:addResources | ecs:cloudServers:listServersDetails<br>evs:volumes:list |
| cbr:vaults:setResources | PUT /v3/{project_id}/vaults/{vault_id}/set-resources | cbr:vaults:setResources |  |
| cbr:vaults:associatePolicy | POST /v3/{project_id}/vaults/{vault_id}/associatepolicy | cbr:vaults:associatePolicy |  |
| cbr:vaults:dissociatePolicy | POST /v3/{project_id}/vaults/{vault_id}/dissociatepolicy | cbr:vaults:dissociatePolicy |  |
| cbr:vaults:listExternalVaults | GET /v3/{project_id}/vaults/external | cbr:vaults:listExternalVaults |  |
| cbr:vaults:migrateResources | POST /v3/{project_id}/vaults/{vault_id}/migrateresources | cbr:vaults:migrateResources |  |
| cbr:backups:sync | POST /v3/{project_id}/backups/sync | cbr:backups:sync |  |
| cbr:backups:get | GET /v3/{project_id}/backups/{backup_id} | cbr:backups:get |  |
| cbr:backups:showMetadata | GET /v3/{project_id}/backups/{backup_id}/metadata | cbr:backups:showMetadata |  |
| cbr:backups:list | GET /v3/{project_id}/backups | cbr:backups:list |  |
| cbr:backups:delete | DELETE /v3/{project_id}/backups/{backup_id} | cbr:backups:delete |  |
| cbr:backups:replicate | POST /v3/{project_id}/backups/{backup_id}/replicate | cbr:backups:replicate |  |
| cbr:backups:restore | POST /v3/{project_id}/backups/{backup_id}/restore | cbr:backups:restore | ecs:cloudServers:listServersDetails<br>evs:volumes:list |
| cbr:backups:update | PUT /v3/{project_id}/backups/{backup_id} | cbr:backups:update |  |
| cbr:policies:list | GET /v3/{project_id}/policies | cbr:policies:list |  |
| cbr:policies:create | POST /v3/{project_id}/policies | cbr:policies:create |  |
| cbr:policies:get | GET /v3/{project_id}/policies/{policy_id} | cbr:policies:get |  |
| cbr:policies:update | PUT /v3/{project_id}/policies/{policy_id} | cbr:policies:update |  |
| cbr:policies:delete | DELETE /v3/{project_id}/policies/{policy_id} | cbr:policies:delete |  |
| cbr:vaults:listProtectables | GET /v3/{project_id}/protectables/{protectable_type}/instances | cbr:vaults:listProtectables | ecs:cloudServers:listServersDetails<br>evs:volumes:list |
| cbr:vaults:getProtectables | GET /v3/{project_id}/protectables/{protectable_type}/instances/{instance_id} | cbr:vaults:getProtectables | ecs:cloudServers:listServersDetails<br>evs:volumes:list |
| cbr:backups:queryReplicationCapability | GET /v3/{project_id}/replication-capabilities | cbr:backups:queryReplicationCapability |  |
| cbr:backups:checkAgent | POST /v3/{project_id}/agent/check | cbr:backups:checkAgent |  |
| cbr:vaults:listResourceInstances | POST /v3/{project_id}/vault/resource_instances/action | cbr:vaults:listResourceInstances |  |
| cbr:vaults:bulkCreateOrDeleteTags | POST /v3/{project_id}/vault/{vault_id}/tags/action | cbr:vaults:bulkCreateOrDeleteTags |  |
| cbr:vaults:setTags | POST /v3/{project_id}/vault/{vault_id}/tags | cbr:vaults:setTags |  |
| cbr:vaults:deleteTags | DELETE /v3/{project_id}/vault/{vault_id}/tags/{key} | cbr:vaults:deleteTags |  |
| cbr:vaults:getTags | GET /v3/{project_id}/vault/{vault_id}/tags | cbr:vaults:getTags |  |
| cbr:vaults:listProjectTags | GET /v3/{project_id}/vault/tags | cbr:vaults:listProjectTags |  |
| cbr:backups:listStorageUsage | GET /v3/{project_id}/storage_usage | cbr:backups:listStorageUsage |  |
| cbr:vaults:updateOrder | PUT /v3/{project_id}/orders/{order_id} | cbr:vaults:updateOrder |  |
| cbr:agents:addPath | POST /v3/{project_id}/agents/{agent_id}/add-path | cbr:agents:addPath |  |
| cbr:agents:get | GET /v3/{project_id}/agents/{agent_id} | cbr:agents:get |  |
| cbr:agents:update | PUT /v3/{project_id}/agents/{agent_id} | cbr:agents:update |  |
| cbr:agents:register | POST /v3/{project_id}/agents | cbr:agents:register |  |
| cbr:agents:delete | DELETE /v3/{project_id}/agents/{agent_id} | cbr:agents:delete |  |
| cbr:agents:removePath | POST /v3/{project_id}/agents/{agent_id}/remove-path | cbr:agents:removePath |  |
| cbr:agents:list | GET /v3/{project_id}/agents | cbr:agents:list |  |
| cbr:backups:migratesCreate | POST /v3/migrates | cbr:backups:migratesCreate |  |
| cbr:backups:migratesIndex | GET /v3/migrates | cbr:backups:migratesIndex |  |
| cbr:organizationPolicies:create | POST /v3/{project_id}/organization-policies | cbr:organizationPolicies:create |  |
| cbr:organizationPolicies:listPolicyDetail | GET /v3/{project_id}/organization-policies/{organization_policy_id}/policy-detail | cbr:organizationPolicies:listPolicyDetail |  |
| cbr:organizationPolicies:delete | DELETE /v3/{project_id}/organization-policies/{organization_policy_id} | cbr:organizationPolicies:delete |  |
| cbr:organizationPolicies:update | PUT /v3/{project_id}/organization-policies/{organization_policy_id} | cbr:organizationPolicies:update |  |
| cbr:organizationPolicies:list | GET /v3/{project_id}/organization-policies | cbr:organizationPolicies:list |  |
| cbr:organizationPolicies:get | GET /v3/{project_id}/organization-policies/{organization_policy_id} | cbr:organizationPolicies:get |  |
