## RocketMQ

来源：/Users/sailv/IdeaProjects/actions/pdf/RocketMQ.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| dms:message:get | GET /v2/{engine}/{project_id}/instances/{instance_id}/messages | dms:message:get |  |
| dms:instance:delete | POST /v2/{project_id}/instances/action | dms:instance:delete |  |
| dms:instance:list | GET /v2/{project_id}/instances | dms:instance:list |  |
| dms:instance:getDetail | GET /v2/{project_id}/instances/{instance_id} | dms:instance:getDetail | vpc:vpcs:get<br>vpc:ports:get<br>vpc:securityGroups:get<br>vpc:subnets:get<br>eip:publicIps:get |
| dms:instance:update | PUT /v2/{project_id}/instances/{instance_id} | dms:instance:update | vpc:vpcs:get<br>vpc:subnets:get<br>eip:publicIps:get<br>eip:publicIps:update<br>vpc:ports:get<br>vpc:securityGroups:get<br>vpc:securityGroups:update |
| dms:instance:delete | DELETE /v2/{project_id}/instances/{instance_id} | dms:instance:delete |  |
| dms:message:getTrace | GET /v2/{engine}/{project_id}/instances/{instance_id}/trace | dms:message:getTrace |  |
| dms:topic:list | GET /v2/{project_id}/instances/{instance_id}/topics | dms:topic:list |  |
| dms:topic:create | POST /v2/{project_id}/instances/{instance_id}/topics | dms:topic:create | dms:topic:delete |
| dms:user:list | GET /v2/{project_id}/instances/{instance_id}/users | dms:user:list |  |
| dms:user:create | POST /v2/{project_id}/instances/{instance_id}/users | dms:user:create |  |
| dms:user:get | GET /v2/{project_id}/instances/{instance_id}/users/{user_name} | dms:user:get |  |
| dms:user:delete | DELETE /v2/{project_id}/instances/{instance_id}/users/{user_name} | dms:user:delete |  |
| dms:user:modify | PUT /v2/{project_id}/instances/{instance_id}/users/{user_name} | dms:user:modify |  |
| dms:topic:getAccessPolicy | GET /v2/{project_id}/instances/{instance_id}/topics/{topic}/accesspolicy | dms:topic:getAccessPolicy |  |
| dms:group:getAccessPolicy | GET /v2/{engine}/{project_id}/instances/{instance_id}/groups/{group_id}/accesspolicy | dms:group:getAccessPolicy |  |
| dms:topic:get | GET /v2/{project_id}/instances/{instance_id}/topics/{topic}/status | dms:topic:get |  |
| dms:topic:get | GET /v2/{project_id}/instances/{instance_id}/topics/{topic}/groups | dms:topic:get |  |
| dms:group:get | GET /v2/{project_id}/instances/{instance_id}/groups/{group}/topics | dms:group:get |  |
| dms:group:resetConsumeOffset | POST /v2/{engine}/{project_id}/instances/{instance_id}/groups/{group_id}/reset-message-offset | dms:group:resetConsumeOffset |  |
| dms:broker:list | GET /v2/{project_id}/instances/{instance_id}/brokers | dms:broker:list |  |
| dms:group:list | GET /v2/{project_id}/instances/{instance_id}/groups | dms:group:list |  |
| dms:group:modify | PUT /v2/{project_id}/instances/{instance_id}/groups | dms:group:modify |  |
| dms:group:create | POST /v2/{project_id}/instances/{instance_id}/groups | dms:group:create | dms:group:delete |
| dms:group:get | GET /v2/{project_id}/instances/{instance_id}/groups/{group} | dms:group:get |  |
| dms:group:modify | PUT /v2/{project_id}/instances/{instance_id}/groups/{group} | dms:group:modify |  |
| dms:group:delete | DELETE /v2/{project_id}/instances/{instance_id}/groups/{group} | dms:group:delete |  |
| dms:topic:get | GET /v2/{project_id}/instances/{instance_id}/topics/{topic} | dms:topic:get |  |
| dms:topic:modify | PUT /v2/{project_id}/instances/{instance_id}/topics/{topic} | dms:topic:modify |  |
| dms:topic:delete | DELETE /v2/{project_id}/instances/{instance_id}/topics/{topic} | dms:topic:delete |  |
| dms:instance:create | POST /v2/{engine}/{project_id}/instances | dms:instance:create | vpc:vpcs:get<br>vpc:vpcs:list<br>vpc:ports:get<br>vpc:ports:create<br>vpc:ports:update<br>vpc:ports:delete<br>vpc:securityGroups:get<br>vpc:subnets:get<br>eip:publicIps:get<br>eip:publicIps:list<br>eip:publicIps:update |
| dms:instance:update | POST /v2/{project_id}/rocketmq/{instance_id}/tags/action | dms:instance:update |  |
| dms:instance:getDetail | GET /v2/{project_id}/rocketmq/{instance_id}/tags | dms:instance:getDetail |  |
| dms:instance:getDetail | GET /v2/{project_id}/rocketmq/tags | dms:instance:getDetail |  |
| dms:group:get | GET /v2/rocketmq/{project_id}/instances/{instance_id}/groups/{group}/clients | dms:group:get |  |
| dms:instance:resendDlqMsg | POST /v2/{engine}/{project_id}/instances/{instance_id}/messages/deadletter-resend | dms:instance:resendDlqMsg |  |
| dms:message:send | POST /v2/{engine}/{project_id}/instances/{instance_id}/messages/resend | dms:message:send |  |
| dms:instance:createMetadataMigrationTask | POST /v2/{project_id}/instances/{instance_id}/metadata | dms:instance:createMetadataMigrationTask |  |
| dms:instance:listMetadataMigrationTasks | GET /v2/{project_id}/instances/{instance_id}/metadata | dms:instance:listMetadataMigrationTasks |  |
| dms:instance:deleteMetadataMigrationTask | POST /v2/{project_id}/instances/{instance_id}/metadata/batch-delete | dms:instance:deleteMetadataMigrationTask |  |
| dms:instance:getDetail | GET /v2/{project_id}/rocketmq/instances/{instance_id}/configs | dms:instance:getDetail |  |
| dms:instance:modifyConfig | PUT /v2/{project_id}/rocketmq/instances/{instance_id}/configs | dms:instance:modifyConfig |  |
