## NAT

来源：/Users/sailv/IdeaProjects/actions/pdf/NAT.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| nat:privateNatGateways:list | GET /v3/{project_id}/private-nat/gateways | nat:privateNatGateways:list |  |
| nat:privateNatGateways:create | POST /v3/{project_id}/private-nat/gateways | nat:privateNatGateways:create |  |
| nat:privateNatGateways:delete | DELETE /v3/{project_id}/private-nat/gateways/{gateway_id} | nat:privateNatGateways:delete |  |
| nat:privateNatGateways:get | GET /v3/{project_id}/private-nat/gateways/{gateway_id} | nat:privateNatGateways:get |  |
| nat:privateNatGateways:update | PUT /v3/{project_id}/private-nat/gateways/{gateway_id} | nat:privateNatGateways:update |  |
| nat:privateNatDnatRules:list | GET /v3/{project_id}/private-nat/dnat-rules | nat:privateNatDnatRules:list |  |
| nat:privateNatDnatRules:create | POST /v3/{project_id}/private-nat/dnat-rules | nat:privateNatDnatRules:create |  |
| nat:privateNatDnatRules:delete | DELETE /v3/{project_id}/private-nat/dnat-rules/{dnat_rule_id} | nat:privateNatDnatRules:delete |  |
| nat:privateNatDnatRules:get | GET /v3/{project_id}/private-nat/dnat-rules/{dnat_rule_id} | nat:privateNatDnatRules:get |  |
| nat:privateNatDnatRules:update | PUT /v3/{project_id}/private-nat/dnat-rules/{dnat_rule_id} | nat:privateNatDnatRules:update |  |
| nat:privateNatSnatRules:list | GET /v3/{project_id}/private-nat/snat-rules | nat:privateNatSnatRules:list |  |
| nat:privateNatSnatRules:create | POST /v3/{project_id}/private-nat/snat-rules | nat:privateNatSnatRules:create |  |
| nat:privateNatSnatRules:delete | DELETE /v3/{project_id}/private-nat/snat-rules/{snat_rule_id} | nat:privateNatSnatRules:delete |  |
| nat:privateNatSnatRules:get | GET /v3/{project_id}/private-nat/snat-rules/{snat_rule_id} | nat:privateNatSnatRules:get |  |
| nat:privateNatSnatRules:update | PUT /v3/{project_id}/private-nat/snat-rules/{snat_rule_id} | nat:privateNatSnatRules:update |  |
| nat:privateNatTransitIps:list | GET /v3/{project_id}/private-nat/transit-ips | nat:privateNatTransitIps:list |  |
| nat:privateNatTransitIps:create | POST /v3/{project_id}/private-nat/transit-ips | nat:privateNatTransitIps:create |  |
| nat:privateNatTransitIps:delete | DELETE /v3/{project_id}/private-nat/transit-ips/{transit_ip_id} | nat:privateNatTransitIps:delete |  |
| nat:privateNatTransitIps:get | GET /v3/{project_id}/private-nat/transit-ips/{transit_ip_id} | nat:privateNatTransitIps:get |  |
| nat:privateNatGateways:listTags | POST /v3/{project_id}/private-nat-gateways/resource_instances/action | nat:privateNatGateways:listTags |  |
| nat:privateNatGateways:createTags | POST /v3/{project_id}/private-nat-gateways/{resource_id}/tags/action | nat:privateNatGateways:createTags | nat:privateNatGateways:deleteTags |
| nat:privateNatGateways:createTags | POST /v3/{project_id}/private-nat-gateways/{resource_id}/tags | nat:privateNatGateways:createTags |  |
| nat:privateNatGateways:listTags | GET /v3/{project_id}/private-nat-gateways/{resource_id}/tags | nat:privateNatGateways:listTags |  |
| nat:privateNatGateways:deleteTags | DELETE /v3/{project_id}/private-nat-gateways/{resource_id}/tags/{key} | nat:privateNatGateways:deleteTags |  |
| nat:privateNatGateways:listTags | GET /v3/{project_id}/private-nat-gateways/tags | nat:privateNatGateways:listTags |  |
| nat:privateNatTransitIps:listTags | POST /v3/{project_id}/transit-ips/resource_instances/action | nat:privateNatTransitIps:listTags |  |
| nat:privateNatTransitIps:createTags | POST /v3/{project_id}/transit-ips/{resource_id}/tags/action | nat:privateNatTransitIps:createTags | nat:privateNatTransitIps:deleteTags |
| nat:privateNatTransitIps:createTags | POST /v3/{project_id}/transit-ips/{resource_id}/tags | nat:privateNatTransitIps:createTags |  |
| nat:privateNatTransitIps:listTags | GET /v3/{project_id}/transit-ips/{resource_id}/tags | nat:privateNatTransitIps:listTags |  |
| nat:privateNatTransitIps:deleteTags | DELETE /v3/{project_id}/transit-ips/{resource_id}/tags/{key} | nat:privateNatTransitIps:deleteTags |  |
| nat:privateNatTransitIps:listTags | GET /v3/{project_id}/transit-ips/tags | nat:privateNatTransitIps:listTags | nat:transitSubnets:list |
| nat:transitSubnets:create | POST /v3/{project_id}/private-nat/transit-subnets | nat:transitSubnets:create |  |
| nat:transitSubnets:delete | DELETE /v3/{project_id}/private-nat/transit-subnets/{transit_subnet_id} | nat:transitSubnets:delete |  |
| nat:transitSubnets:get | GET /v3/{project_id}/private-nat/transit-subnets/{transit_subnet_id} | nat:transitSubnets:get |  |
| nat:transitSubnets:update | PUT /v3/{project_id}/private-nat/transit-subnets/{transit_subnet_id} | nat:transitSubnets:update |  |
| nat:transitSubnets:listTags | POST /v3/{project_id}/transit-subnets/resource_instances/action | nat:transitSubnets:listTags |  |
| nat:transitSubnets:createTags | POST /v3/{project_id}/transit-subnets/{resource_id}/tags/action | nat:transitSubnets:createTags | nat:transitSubnets:deleteTags |
| nat:transitSubnets:createTags | POST /v3/{project_id}/transit-subnets/{resource_id}/tags | nat:transitSubnets:createTags |  |
| nat:transitSubnets:listTags | GET /v3/{project_id}/transit-subnets/{resource_id}/tags | nat:transitSubnets:listTags |  |
| nat:transitSubnets:deleteTags | DELETE /v3/{project_id}/transit-subnets/{resource_id}/tags/{key} | nat:transitSubnets:deleteTags |  |
| nat:transitSubnets:listTags | GET /v3/{project_id}/transit-subnets/tags | nat:transitSubnets:listTags |  |
| nat:natGateways:list | GET /v2/{project_id}/nat_gateways | nat:natGateways:list |  |
| nat:natGateways:create | POST /v2/{project_id}/nat_gateways | nat:natGateways:create |  |
| nat:natGateways:delete | DELETE /v2/{project_id}/nat_gateways/{nat_gateway_id} | nat:natGateways:delete |  |
| nat:natGateways:get | GET /v2/{project_id}/nat_gateways/{nat_gateway_id} | nat:natGateways:get |  |
| nat:natGateways:update | PUT /v2/{project_id}/nat_gateways/{nat_gateway_id} | nat:natGateways:update |  |
| nat:dnatRules:list | GET /v2/{project_id}/dnat_rules | nat:dnatRules:list |  |
| nat:dnatRules:create | POST /v2/{project_id}/dnat_rules | nat:dnatRules:create | eip:publicIps:associateInstance |
| nat:dnatRules:get | GET /v2/{project_id}/dnat_rules/{dnat_rule_id} | nat:dnatRules:get |  |
| nat:dnatRules:update | PUT /v2/{project_id}/dnat_rules/{dnat_rule_id} | nat:dnatRules:update | eip:publicIps:associateInstance<br>eip:publicIps:disassociateInstance |
| nat:dnatRules:create | POST /v2/{project_id}/dnat_rules/batch | nat:dnatRules:create | eip:publicIps:associateInstance |
| nat:dnatRules:delete | DELETE /v2/{project_id}/nat_gateways/{nat_gateway_id}/dnat_rules/{dnat_rule_id} | nat:dnatRules:delete | eip:publicIps:disassociateInstance |
| nat:snatRules:list | GET /v2/{project_id}/snat_rules | nat:snatRules:list |  |
| nat:snatRules:create | POST /v2/{project_id}/snat_rules | nat:snatRules:create | eip:publicIps:associateInstance |
| nat:snatRules:get | GET /v2/{project_id}/snat_rules/{snat_rule_id} | nat:snatRules:get |  |
| nat:snatRules:update | PUT /v2/{project_id}/snat_rules/{snat_rule_id} | nat:snatRules:update | eip:publicIps:associateInstance<br>eip:publicIps:disassociateInstance |
| nat:snatRules:delete | DELETE /v2/{project_id}/nat_gateways/{nat_gateway_id}/snat_rules/{snat_rule_id} | nat:snatRules:delete | eip:publicIps:disassociateInstance |
| nat:natGateways:listTags | POST /v3/{project_id}/nat_gateways/resource_instances/action | nat:natGateways:listTags |  |
| nat:natGateways:createTags | POST /v3/{project_id}/nat_gateways/{nat_gateway_id}/tags/action | nat:natGateways:createTags | nat:natGateways:deleteTags |
| nat:natGateways:createTags | POST /v3/{project_id}/nat_gateways/{nat_gateway_id}/tags | nat:natGateways:createTags |  |
| nat:natGateways:listTags | GET /v3/{project_id}/nat_gateways/{nat_gateway_id}/tags | nat:natGateways:listTags |  |
| nat:natGateways:deleteTags | DELETE /v3/{project_id}/nat_gateways/{nat_gateway_id}/tags/{key} | nat:natGateways:deleteTags |  |
| nat:natGateways:listTags | GET /v3/{project_id}/nat_gateways/tags | nat:natGateways:listTags |  |
