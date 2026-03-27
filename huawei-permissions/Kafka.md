## Kafka

来源：/Users/sailv/IdeaProjects/actions/pdf/Kafka.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| dms:message:get | GET /v2/{project_id}/instances/{instance_id}/messages | dms:message:get |  |
| dms:message:delete | POST /v2/{project_id}/kafka/instances/{instance_id}/topics/{topic}/messages/delete | dms:message:delete |  |
| dms:instance:modifyAuthInfo | PUT /v2/{project_id}/instances/{instance_id}/kafka-manager-password | dms:instance:modifyAuthInfo |  |
| dms:instance:modifyStatus | PUT /v2/{project_id}/instances/{instance_id}/restart-kafka-manager | dms:instance:modifyStatus |  |
| dms:instance:closeManager | DELETE /v2/{project_id}/kafka/instances/{instance_id}/management | dms:instance:closeManager |  |
| dms:instance:delete | POST /v2/{project_id}/instances/action | dms:instance:delete |  |
| dms:instance:list | GET /v2/{project_id}/instances | dms:instance:list |  |
| dms:instance:scale | POST /v2/{project_id}/kafka/instances/{instance_id}/extend | dms:instance:scale |  |
| dms:instance:getDetail | GET /v2/{project_id}/kafka/instances/{instance_id}/extend | dms:instance:getDetail |  |
| dms:instance:connector | POST /v2/{project_id}/instances/{instance_id}/connector | dms:instance:connector | vpc:vpcs:get<br>vpc:vpcs:list<br>vpc:ports:get<br>vpc:ports:create<br>vpc:ports:update<br>vpc:ports:delete<br>vpc:securityGroups:get<br>vpc:subnets:get<br>eip:publicIps:get<br>eip:publicIps:list<br>eip:publicIps:update |
| dms:instance:getDetail | GET /v2/{project_id}/instances/{instance_id} | dms:instance:getDetail | vpc:vpcs:get<br>vpc:ports:get<br>vpc:securityGroups:get<br>vpc:subnets:get<br>eip:publicIps:get |
| dms:instance:update | PUT /v2/{project_id}/instances/{instance_id} | dms:instance:update | vpc:vpcs:get<br>vpc:subnets:get<br>eip:publicIps:get<br>eip:publicIps:update<br>vpc:ports:get<br>vpc:securityGroups:get<br>vpc:securityGroups:update |
| dms:instance:upgrade | POST /v2/{project_id}/kafka/instances/{instance_id}/upgrade | dms:instance:upgrade |  |
| dms:instance:delete | DELETE /v2/{project_id}/instances/{instance_id} | dms:instance:delete |  |
| dms:instance:createConnectorSinkTask | POST /v2/{project_id}/instances/{instance_id}/connector/tasks | dms:instance:createConnectorSinkTask | dms:instance:createConnectorTask |
| dms:instance:listConnectorSinkTask | GET /v2/{project_id}/instances/{instance_id}/connector/tasks | dms:instance:listConnectorSinkTask | dms:instance:listConnectorTasks |
| dms:instance:updateConnectorSinkTask | PUT /v2/{project_id}/instances/{instance_id}/connector/tasks/{task_id}/pause | dms:instance:updateConnectorSinkTask |  |
| dms:instance:updateConnectorSinkTask | PUT /v2/{project_id}/instances/{instance_id}/connector/tasks/{task_id}/resume | dms:instance:updateConnectorSinkTask |  |
| dms:instance:getConnectorSinkTask | GET /v2/{project_id}/instances/{instance_id}/connector/tasks/{task_id} | dms:instance:getConnectorSinkTask | dms:instance:getConnectorTask |
| dms:instance:deleteConnectorSinkTask | DELETE /v2/{project_id}/instances/{instance_id}/connector/tasks/{task_id} | dms:instance:deleteConnectorSinkTask | dms:instance:deleteConnectorTask |
| dms:instance:resetAuthInfo | POST /v2/{project_id}/instances/{instance_id}/password | dms:instance:resetAuthInfo |  |
| dms:instance:getBackgroundTask | GET /v2/{project_id}/instances/{instance_id}/tasks | dms:instance:getBackgroundTask |  |
| dms:instance:getBackgroundTask | GET /v2/{project_id}/instances/{instance_id}/tasks/{task_id} | dms:instance:getBackgroundTask |  |
| dms:instance:deleteBackgroundTask | DELETE /v2/{project_id}/instances/{instance_id}/tasks/{task_id} | dms:instance:deleteBackgroundTask |  |
| dms:topic:list | GET /v2/{project_id}/instances/{instance_id}/topics | dms:topic:list |  |
| dms:topic:modify | PUT /v2/{project_id}/instances/{instance_id}/topics | dms:topic:modify |  |
| dms:topic:create | POST /v2/{project_id}/instances/{instance_id}/topics | dms:topic:create |  |
| dms:instance:getTopicDiskUsage | GET /v2/{project_id}/instances/{instance_id}/topics/diskusage | dms:instance:getTopicDiskUsage |  |
| dms:topic:delete | POST /v2/{project_id}/instances/{instance_id}/topics/delete | dms:topic:delete |  |
| dms:instance:update | POST /v2/{project_id}/instances/{instance_id}/crossvpc/modify | dms:instance:update |  |
| dms:user:list | GET /v2/{project_id}/instances/{instance_id}/users | dms:user:list |  |
| dms:user:delete | PUT /v2/{project_id}/instances/{instance_id}/users | dms:user:delete |  |
| dms:user:create | POST /v2/{project_id}/instances/{instance_id}/users | dms:user:create |  |
| dms:user:modify | PUT /v2/{project_id}/instances/{instance_id}/users/{user_name} | dms:user:modify |  |
| dms:topic:autoCreate | POST /v2/{project_id}/instances/{instance_id}/autotopic | dms:topic:autoCreate |  |
| dms:message:get | GET /v2/{project_id}/instances/{instance_id}/management/topics/{topic}/partitions/{partition}/beginning-message | dms:message:get |  |
| dms:message:get | GET /v2/{project_id}/instances/{instance_id}/management/topics/{topic}/partitions/{partition}/end-message | dms:message:get |  |
| dms:instance:getDetail | GET /v2/{project_id}/instances/{instance_id}/management/cluster | dms:instance:getDetail |  |
| dms:group:get | GET /v2/{project_id}/instances/{instance_id}/management/groups/{group} | dms:group:get |  |
| dms:message:get | GET /v2/{project_id}/instances/{instance_id}/management/topics/{topic}/partitions/{partition}/message | dms:message:get |  |
| dms:message:get | GET /v2/{project_id}/instances/{instance_id}/management/topics/{topic}/messages | dms:message:get |  |
| dms:coordinator:list | GET /v2/{project_id}/instances/{instance_id}/management/coordinators | dms:coordinator:list |  |
| dms:group:list | GET /v2/{project_id}/instances/{instance_id}/groups | dms:group:list |  |
| dms:instance:create | POST /v2/{project_id}/kafka/instances | dms:instance:create | vpc:vpcs:get<br>vpc:vpcs:list<br>vpc:ports:get<br>vpc:ports:create<br>vpc:ports:update<br>vpc:ports:delete<br>vpc:securityGroups:get<br>vpc:subnets:get<br>eip:publicIps:get<br>eip:publicIps:list<br>eip:publicIps:update |
| dms:topic:getAccessPolicy | GET /v1/{project_id}/instances/{instance_id}/topics/{topic_name}/accesspolicy | dms:topic:getAccessPolicy |  |
| dms:topic:setAccessPolicy | POST /v1/{project_id}/instances/{instance_id}/topics/accesspolicy | dms:topic:setAccessPolicy |  |
| dms:instance:getDetail | GET /v2/{project_id}/instances/{instance_id}/ces-hierarchy | dms:instance:getDetail |  |
| dms:instance:update | POST /v2/{project_id}/kafka/{instance_id}/tags/action | dms:instance:update |  |
| dms:instance:reassignTopic | POST /v2/{project_id}/kafka/instances/{instance_id}/reassign | dms:instance:reassignTopic |  |
| dms:group:delete | POST /v2/{project_id}/instances/{instance_id}/groups/batch-delete | dms:group:delete |  |
| dms:group:create | POST /v2/{project_id}/kafka/instances/{instance_id}/group | dms:group:create |  |
| dms:group:modify | PUT /v2/{engine}/{project_id}/instances/{instance_id}/groups/{group} | dms:group:modify |  |
| dms:instance:connector | POST /v2/{project_id}/kafka/instances/{instance_id}/delete-connector | dms:instance:connector |  |
| dms:message:send | POST /v2/{project_id}/instances/{instance_id}/messages/action | dms:message:send |  |
| dms:topic:get | GET /v2/{project_id}/kafka/instances/{instance_id}/topics/{topic}/partitions | dms:topic:get |  |
| dms:topic:get | GET /v2/{project_id}/kafka/instances/{instance_id}/topics/{topic}/producers | dms:topic:get |  |
| dms:user:modify | PUT /v2/{engine}/{project_id}/instances/{instance_id}/users/{user_name} | dms:user:modify |  |
| dms:instance:restore | POST /v2/{project_id}/recycle | dms:instance:restore |  |
| dms:connector:validate | POST /v2/{project_id}/instances/{instance_id}/connector/validate | dms:connector:validate |  |
| dms:group:deleteConsumeOffset | POST /v2/kafka/{project_id}/instances/{instance_id}/groups/{group}/delete-offset | dms:group:deleteConsumeOffset |  |
| dms:instance:createDiagnosisTask | POST /v2/{project_id}/kafka/instances/{instance_id}/message-diagnosis-tasks | dms:instance:createDiagnosisTask |  |
| dms:instance:deleteClientQuota | DELETE /v2/kafka/{project_id}/instances/{instance_id}/kafka-user-client-quota | dms:instance:deleteClientQuota |  |
| dms:instance:setClientQuota | POST /v2/kafka/{project_id}/instances/{instance_id}/kafka-user-client-quota | dms:instance:setClientQuota |  |
| dms:instance:modifyClientQuota | PUT /v2/kafka/{project_id}/instances/{instance_id}/kafka-user-client-quota | dms:instance:modifyClientQuota |  |
| dms:instance:getClientQuota | GET /v2/kafka/{project_id}/instances/{instance_id}/kafka-user-client-quota | dms:instance:getClientQuota |  |
| dms:instance:deleteDiagnosisReport | DELETE /v2/{project_id}/kafka/instances/{instance_id}/message-diagnosis-tasks | dms:instance:deleteDiagnosisReport |  |
| dms:instance:listScheduledTasks | GET /v2/{project_id}/instances/{instance_id}/scheduled-tasks | dms:instance:listScheduledTasks |  |
| dms:instance:modifyScheduledTask | PUT /v2/{project_id}/instances/{instance_id}/scheduled-tasks/{task_id} | dms:instance:modifyScheduledTask |  |
| dms:instance:deleteScheduledTask | DELETE /v2/{project_id}/instances/{instance_id}/scheduled-tasks/{task_id} | dms:instance:deleteScheduledTask |  |
| dms:instance:getLogInfo | GET /v2/kafka/{project_id}/instances/{instance_id}/log/rebalance-log | dms:instance:getLogInfo |  |
| dms:instance:enableLog | POST /v2/kafka/{project_id}/instances/{instance_id}/log/rebalance-log | dms:instance:enableLog |  |
| dms:instance:disableLog | DELETE /v2/kafka/{project_id}/instances/{instance_id}/log/rebalance-log | dms:instance:disableLog |  |
| dms:instance:getDiagnosisReport | GET /v2/{project_id}/kafka/instances/{instance_id}/message-diagnosis/{report_id} | dms:instance:getDiagnosisReport |  |
| dms:instance:getTopicQuotas | GET /v2/kafka/{project_id}/instances/{instance_id}/kafka-topic-quota | dms:instance:getTopicQuotas |  |
| dms:topic:modifyQuota | PUT /v2/kafka/{project_id}/instances/{instance_id}/kafka-topic-quota | dms:topic:modifyQuota |  |
| dms:topic:setQuota | POST /v2/kafka/{project_id}/instances/{instance_id}/kafka-topic-quota | dms:topic:setQuota |  |
| dms:topic:deleteQuota | DELETE /v2/kafka/{project_id}/instances/{instance_id}/kafka-topic-quota | dms:topic:deleteQuota |  |
| dms:instance:listDiagnosisReport | GET /v2/{project_id}/kafka/instances/{instance_id}/message-diagnosis-tasks | dms:instance:listDiagnosisReport |  |
| dms:instance:getDetail | GET /v2/{project_id}/instances/{instance_id}/configs | dms:instance:getDetail |  |
| dms:instance:modifySslSwitch | POST /v2/{project_id}/{engine}/instances/{instance_id}/plain-ssl-switch | dms:instance:modifySslSwitch |  |
| dms:instance:updateConnectorTask | PUT /v2/{project_id}/instances/{instance_id}/connector/tasks/{task_id} | dms:instance:updateConnectorTask |  |
