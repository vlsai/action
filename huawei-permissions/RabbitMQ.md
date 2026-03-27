## RabbitMQ

来源：/Users/sailv/IdeaProjects/actions/pdf/RabbitMQ.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| dms:instance:delete | POST /v2/{project_id}/instances/action | dms:instance:delete |  |
| dms:instance:list | GET /v2/{project_id}/instances | dms:instance:list |  |
| dms:instance:scale | POST /v2/{engine}/{project_id}/instances/{instance_id}/extend | dms:instance:scale |  |
| dms:instance:getDetail | GET /v2/{engine}/{project_id}/instances/{instance_id}/extend | dms:instance:getDetail |  |
| dms:instance:getDetail | GET /v2/{project_id}/instances/{instance_id} | dms:instance:getDetail | vpc:vpcs:get<br>vpc:ports:get<br>vpc:securityGroups:get<br>vpc:subnets:get<br>eip:publicIps:get |
| dms:instance:update | PUT /v2/{project_id}/instances/{instance_id} | dms:instance:update | vpc:vpcs:get<br>vpc:subnets:get<br>eip:publicIps:get<br>eip:publicIps:update<br>vpc:ports:get<br>vpc:securityGroups:get<br>vpc:securityGroups:update |
| dms:instance:delete | DELETE /v2/{project_id}/instances/{instance_id} | dms:instance:delete |  |
| dms:instance:resetAuthInfo | POST /v2/{project_id}/instances/{instance_id}/password | dms:instance:resetAuthInfo |  |
| dms:instance:getBackgroundTask | GET /v2/{project_id}/instances/{instance_id}/tasks | dms:instance:getBackgroundTask |  |
| dms:instance:getBackgroundTask | GET /v2/{project_id}/instances/{instance_id}/tasks/{task_id} | dms:instance:getBackgroundTask |  |
| dms:instance:deleteBackgroundTask | DELETE /v2/{project_id}/instances/{instance_id}/tasks/{task_id} | dms:instance:deleteBackgroundTask |  |
| dms:plugin:list | GET /v2/{project_id}/instances/{instance_id}/rabbitmq/plugins | dms:plugin:list |  |
| dms:plugin:modifyStatus | PUT /v2/{project_id}/instances/{instance_id}/rabbitmq/plugins | dms:plugin:modifyStatus |  |
| dms:instance:create | POST /v2/{engine}/{project_id}/instances | dms:instance:create | vpc:vpcs:get<br>vpc:vpcs:list<br>vpc:ports:get<br>vpc:ports:create<br>vpc:ports:update<br>vpc:ports:delete<br>vpc:securityGroups:get<br>vpc:subnets:get<br>eip:publicIps:get<br>eip:publicIps:list<br>eip:publicIps:update |
| dms:instance:update | POST /v2/{project_id}/rabbitmq/{instance_id}/tags/action | dms:instance:update |  |
| dms:amqpQueue:get | GET /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/queues/{queue} | dms:amqpQueue:get |  |
| dms:exchange:bindingAsSource | POST /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/exchanges/{exchange}/binding | dms:exchange:bindingAsSource | dms:amqpQueue:bindingAsDestination<br>dms:exchange:bindingAsDestination |
| dms:amqpQueue:list | GET /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/queues | dms:amqpQueue:list |  |
| dms:amqpQueue:delete | POST /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/queues | dms:amqpQueue:delete |  |
| dms:amqpQueue:create | PUT /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/queues | dms:amqpQueue:create |  |
| dms:amqpQueue:purge | DELETE /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/queues/{queue}/contents | dms:amqpQueue:purge |  |
| dms:exchange:list | GET /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/exchanges | dms:exchange:list |  |
| dms:exchange:create | PUT /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/exchanges | dms:exchange:create |  |
| dms:exchange:delete | POST /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/exchanges | dms:exchange:delete |  |
| dms:exchange:listBindings | GET /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/exchanges/{exchange}/binding | dms:exchange:listBindings |  |
| dms:exchange:unbind | DELETE /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts/{vhost}/exchanges/{exchange}/destination-type/{destination_type}/destination/{destination}/properties-key/{properties_key}/unbinding | dms:exchange:unbind |  |
| dms:vhost:create | PUT /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts | dms:vhost:create |  |
| dms:vhost:delete | POST /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts | dms:vhost:delete |  |
| dms:vhost:list | GET /v2/rabbitmq/{project_id}/instances/{instance_id}/vhosts | dms:vhost:list |  |
