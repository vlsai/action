## CBH

来源：/Users/sailv/IdeaProjects/actions/pdf/CBH.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| cbh:instance:listInstances | GET /v2/{project_id}/cbs/instance/list | cbh:instance:listInstances | eps:enterpriseProjects:list |
| cbh:instance:startInstance | POST /v2/{project_id}/cbs/instance/start | cbh:instance:startInstance |  |
| cbh:instance:stopInstance | POST /v2/{project_id}/cbs/instance/stop | cbh:instance:stopInstance |  |
| cbh:instance:upgradeInstance | POST /v2/{project_id}/cbs/instance/upgrade | cbh:instance:upgradeInstance |  |
| cbh:instance:loginInstance | POST /v2/{project_id}/cbs/instance/login | cbh:instance:loginInstance |  |
| cbh:instance:resetInstancePassword | PUT /v2/{project_id}/cbs/instance/password | cbh:instance:resetInstancePassword |  |
| cbh:instance:resetInstanceLoginMethod | PUT /v2/{project_id}/cbs/instance/login-method | cbh:instance:resetInstanceLoginMethod |  |
| cbh:instance:deleteInstance | DELETE /v2/{project_id}/cbs/instance | cbh:instance:deleteInstance |  |
| cbh:instance:createInstance | POST /v2/{project_id}/cbs/instance | cbh:instance:createInstance | vpc:quotas:list<br>vpc:subnets:list<br>vpc:subnets:get<br>vpc:securityGroups:list<br>ecs:cloudServerFlavors:get |
| cbh:instance:updateInstanceSecurityGroup | PUT /v2/{project_id}/cbs/instance/{server_id}/security-groups | cbh:instance:updateInstanceSecurityGroup | vpc:ports:update |
| cbh:instance:getInstanceTags | GET /v2/{project_id}/cbs/instance/{resource_id}/tags | cbh:instance:getInstanceTags |  |
| cbh:instance:countInstancesByTag | POST /v2/{project_id}/cbs/instance/count | cbh:instance:countInstancesByTag |  |
| cbh:instance:listInstancesByTag | POST /v2/{project_id}/cbs/instance/filter | cbh:instance:listInstancesByTag |  |
| cbh:instance:bindInstanceEip | POST /v2/{project_id}/cbs/instance/{server_id}/eip/bind | cbh:instance:bindInstanceEip | eip:publicIps:list<br>eip:publicIps:update |
| cbh:instance:unbindInstanceEip | POST /v2/{project_id}/cbs/instance/{server_id}/eip/unbind | cbh:instance:unbindInstanceEip | eip:publicIps:update<br>eip:publicIps:list |
| ecs:cloudServerFlavors:get | GET /v2/{project_id}/cbs/instance/ecs-quota | ecs:cloudServerFlavors:get |  |
| cbh:instance:getInstanceStatus | GET /v2/{project_id}/cbs/instance/{server_id}/status | cbh:instance:getInstanceStatus |  |
| cbh:instance:rebootInstance | POST /v2/{project_id}/cbs/instance/reboot | cbh:instance:rebootInstance |  |
| cbh:instance:alterInstance | PUT /v2/{project_id}/cbs/instance | cbh:instance:alterInstance | evs:quotas:get |
| cbh:instance:operateInstanceTags | POST /v2/{project_id}/cbs/instance/{resource_id}/tags/action | cbh:instance:operateInstanceTags |  |
| cbh:instance:getOmUrl | GET /v2/{project_id}/cbs/instance/get-om-url | cbh:instance:getOmUrl |  |
| cbh:instance:rollbackInstance | POST /v2/{project_id}/cbs/instance/rollback | cbh:instance:rollbackInstance |  |
| cbh:instance:changeInstanceType | PUT /v2/{project_id}/cbs/instance/type | cbh:instance:changeInstanceType | vpc:quotas:list<br>vpc:subnets:list<br>vpc:subnets:get<br>vpc:securityGroups:list<br>ecs:cloudServerFlavors:get |
| cbh:instance:loginInstanceAdmin | GET /v2/{project_id}/cbs/instances/{server_id}/admin-url | cbh:instance:loginInstanceAdmin |  |
| cbh:instance:switchInstanceVpc | PUT /v2/{project_id}/cbs/instance/vpc | cbh:instance:switchInstanceVpc |  |
