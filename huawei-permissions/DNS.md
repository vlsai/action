## DNS

来源：/Users/sailv/IdeaProjects/actions/pdf/DNS.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| dns:zone:list | GET /v2/zones | dns:zone:list |  |
| dns:zone:create | POST /v2/zones | dns:zone:create | dns:tag:set<br>dns:quota:list |
| dns:zone:get | GET /v2/zones/{zone_id} | dns:zone:get |  |
| dns:zone:update | PATCH /v2/zones/{zone_id} | dns:zone:update |  |
| dns:zone:delete | DELETE /v2/zones/{zone_id} | dns:zone:delete | ces:siteMonitorRule:showHealthCheck<br>ces:siteMonitorRule:put<br>ces:siteMonitorRule:delete<br>ces:siteMonitorRule:list |
| dns:zone:get | GET /v2/zones/{zone_id}/nameservers | dns:zone:get |  |
| dns:zone:list | GET /v2/zones | dns:zone:list |  |
| dns:zone:create | POST /v2/zones | dns:zone:create | vpc:vpcs:get<br>dns:tag:set<br>dns:quota:list |
| dns:zone:get | GET /v2/zones/{zone_id} | dns:zone:get |  |
| dns:zone:update | PATCH /v2/zones/{zone_id} | dns:zone:update |  |
| dns:zone:delete | DELETE /v2/zones/{zone_id} | dns:zone:delete | ces:siteMonitorRule:showHealthCheck<br>ces:siteMonitorRule:put<br>ces:siteMonitorRule:delete<br>ces:siteMonitorRule:list |
| dns:zone:get | GET /v2/zones/{zone_id}/nameservers | dns:zone:get |  |
| dns:zone:associaterouter | POST /v2/zones/{zone_id}/associaterouter | dns:zone:associaterouter | vpc:vpcs:get |
| dns:zone:disassociaterouter | POST /v2/zones/{zone_id}/disassociaterouter | dns:zone:disassociaterouter | vpc:vpcs:get |
| dns:zone:setProxyPattern | POST /v2/zones/{zone_id}/actions/set-proxy-pattern | dns:zone:setProxyPattern |  |
| dns:recordset:list | GET /v2/zones/{zone_id}/recordsets | dns:recordset:list |  |
| dns:recordset:create | POST /v2/zones/{zone_id}/recordsets | dns:recordset:create | dns:recordset:associatehealthcheck<br>ces:siteMonitorRule:showHealthCheck<br>ces:siteMonitorRule:put<br>ces:siteMonitorRule:delete<br>ces:siteMonitorRule:list<br>dns:quota:list |
| dns:recordset:get | GET /v2/zones/{zone_id}/recordsets/{recordset_id} | dns:recordset:get |  |
| dns:recordset:update | PUT /v2/zones/{zone_id}/recordsets/{recordset_id} | dns:recordset:update |  |
| dns:recordset:delete | DELETE /v2/zones/{zone_id}/recordsets/{recordset_id} | dns:recordset:delete | dns:recordset:disassociatehealthcheck<br>ces:siteMonitorRule:showHealthCheck<br>ces:siteMonitorRule:put<br>ces:siteMonitorRule:delete<br>ces:siteMonitorRule:list |
| dns:recordset:list | GET /v2/recordsets | dns:recordset:list |  |
| dns:zone:setStatus | PUT /v2/zones/{zone_id}/statuses | dns:zone:setStatus |  |
| dns:recordset:list | GET /v2.1/recordsets | dns:recordset:list |  |
| dns:recordset:create | POST /v2.1/zones/{zone_id}/recordsets | dns:recordset:create | dns:recordset:associatehealthcheck<br>ces:siteMonitorRule:showHealthCheck<br>ces:siteMonitorRule:put<br>ces:siteMonitorRule:delete<br>ces:siteMonitorRule:list<br>dns:quota:list |
| dns:recordset:list | GET /v2.1/zones/{zone_id}/recordsets | dns:recordset:list |  |
| dns:recordset:get | GET /v2.1/zones/{zone_id}/recordsets/{recordset_id} | dns:recordset:get |  |
| dns:recordset:update | PUT /v2.1/zones/{zone_id}/recordsets/{recordset_id} | dns:recordset:update |  |
| dns:recordset:delete | DELETE /v2.1/zones/{zone_id}/recordsets/{recordset_id} | dns:recordset:delete | dns:recordset:disassociatehealthcheck<br>ces:siteMonitorRule:showHealthCheck<br>ces:siteMonitorRule:put<br>ces:siteMonitorRule:delete<br>ces:siteMonitorRule:list |
| dns:recordset:setStatus | PUT /v2.1/recordsets/{recordset_id}/statuses/set | dns:recordset:setStatus |  |
| dns:recordset:create | POST /v2.1/zones/{zone_id}/recordsets/batch/lines | dns:recordset:create | dns:recordset:associatehealthcheck<br>ces:siteMonitorRule:showHealthCheck<br>ces:siteMonitorRule:put<br>ces:siteMonitorRule:delete<br>ces:siteMonitorRule:list<br>dns:quota:list |
| dns:recordset:update | PUT /v2.1/zones/{zone_id}/recordsets | dns:recordset:update |  |
| dns:recordset:delete | DELETE /v2.1/zones/{zone_id}/recordsets | dns:recordset:delete | dns:recordset:disassociatehealthcheck<br>ces:siteMonitorRule:showHealthCheck<br>ces:siteMonitorRule:put<br>ces:siteMonitorRule:delete<br>ces:siteMonitorRule:list |
| dns:ptr:list | GET /v2/reverse/floatingips | dns:ptr:list |  |
| dns:ptr:get | GET /v2/reverse/floatingips/ | dns:ptr:get |  |
| dns:ptr:create | PATCH /v2/reverse/floatingips/ | dns:ptr:create | dns:tag:set<br>eip:publicIps:get<br>dns:quota:list |
| dns:ptr:update | PATCH /v2/reverse/floatingips/ | dns:ptr:update |  |
| dns:ptr:delete | PATCH /v2/reverse/floatingips/ | dns:ptr:delete |  |
| dns:zone:delete | DELETE /v2.1/zones | dns:zone:delete | ces:siteMonitorRule:showHealthCheck<br>ces:siteMonitorRule:put<br>ces:siteMonitorRule:delete<br>ces:siteMonitorRule:list |
| dns:ptr:delete | DELETE /v2.1/reverse/floatingips | dns:ptr:delete |  |
| dns:zone:setStatus | PUT /v2.1/zones/statuses | dns:zone:setStatus |  |
| dns:recordset:setStatus | PUT /v2.1/recordsets/statuses | dns:recordset:setStatus |  |
| dns:recordset:delete | DELETE /v2.1/recordsets | dns:recordset:delete | dns:recordset:disassociatehealthcheck<br>ces:siteMonitorRule:showHealthCheck<br>ces:siteMonitorRule:put<br>ces:siteMonitorRule:delete<br>ces:siteMonitorRule:list |
| dns:tag:get | GET /v2/{project_id}/{resource_type}/tags | dns:tag:get |  |
| dns:tag:get | GET /v2/{project_id}/{resource_type}/{resource_id}/tags | dns:tag:get |  |
| dns:tag:set | POST /v2/{project_id}/{resource_type}/{resource_id}/tags | dns:tag:set |  |
| dns:tag:set | DELETE /v2/{project_id}/{resource_type}/{resource_id}/tags/{key} | dns:tag:set |  |
| dns:tag:set | POST /v2/{project_id}/{resource_type}/{resource_id}/tags/action | dns:tag:set |  |
| dns:tag:get | POST /v2/{project_id}/{resource_type}/resource_instances/action | dns:tag:get |  |
| dns:customLine:create | POST /v2.1/customlines | dns:customLine:create | dns:quota:list |
| dns:customLine:list | GET /v2.1/customlines | dns:customLine:list |  |
| dns:customLine:delete | DELETE /v2.1/customlines/{line_id} | dns:customLine:delete |  |
| dns:customLine:update | PUT /v2.1/customlines/{line_id} | dns:customLine:update |  |
| dns:nameserver:list | GET /v2/nameservers | dns:nameserver:list |  |
| dns:quota:list | GET /v2/quotamg/dns/quotas | dns:quota:list |  |
| dns:endpoint:create | POST /v2.1/endpoints | dns:endpoint:create | vpc:subnets:get<br>vpc:networks:get<br>vpc:ports:list<br>dns:quota:list |
| dns:endpoint:list | GET /v2.1/endpoints | dns:endpoint:list |  |
| dns:endpoint:get | GET /v2.1/endpoints/{endpoint_id} | dns:endpoint:get |  |
| dns:endpoint:update | PUT /v2.1/endpoints/{endpoint_id} | dns:endpoint:update |  |
| dns:endpoint:delete | DELETE /v2.1/endpoints/{endpoint_id} | dns:endpoint:delete | vpc:ports:list<br>vpc:ports:delete |
| dns:endpoint:createIpaddress | POST /v2.1/endpoints/{endpoint_id}/ipaddresses | dns:endpoint:createIpaddress | vpc:subnets:get<br>vpc:networks:get<br>vpc:ports:list |
| dns:endpoint:listIpaddresses | GET /v2.1/endpoints/{endpoint_id}/ipaddresses | dns:endpoint:listIpaddresses |  |
| dns:endpoint:deleteIpaddress | DELETE /v2.1/endpoints/{endpoint_id}/ipaddresses/{ipaddress_id} | dns:endpoint:deleteIpaddress | vpc:ports:list<br>vpc:ports:delete |
| dns:endpoint:listVpcs | GET /v2.1/vpcs | dns:endpoint:listVpcs |  |
| dns:resolverRule:create | POST /v2.1/resolverrules | dns:resolverRule:create |  |
| dns:resolverRule:list | GET /v2.1/resolverrules | dns:resolverRule:list |  |
| dns:resolverRule:associaterouter | POST /v2.1/resolverrules/{resolverrule_id}/associaterouter | dns:resolverRule:associaterouter | vpc:vpcs:get |
| dns:resolverRule:disassociaterouter | POST /v2.1/resolverrules/{resolverrule_id}/disassociaterouter | dns:resolverRule:disassociaterouter |  |
| dns:resolverRule:get | GET /v2.1/resolverrules/{resolverrule_id} | dns:resolverRule:get |  |
| dns:resolverRule:update | PUT /v2.1/resolverrules/{resolverrule_id} | dns:resolverRule:update |  |
| dns:resolverRule:delete | DELETE /v2.1/resolverrules/{resolverrule_id} | dns:resolverRule:delete |  |
| dns:lineGroup:create | POST /v2.1/linegroups | dns:lineGroup:create | dns:quota:list |
| dns:lineGroup:list | GET /v2.1/linegroups | dns:lineGroup:list |  |
| dns:lineGroup:get | GET /v2.1/linegroups/{linegroup_id} | dns:lineGroup:get |  |
| dns:lineGroup:update | PUT /v2.1/linegroups/{linegroup_id} | dns:lineGroup:update |  |
| dns:lineGroup:delete | DELETE /v2.1/linegroups/{linegroup_id} | dns:lineGroup:delete |  |
| dns:zone:enableDnssecConfig | POST /v2/zones/{zone_id}/enable-dnssec | dns:zone:enableDnssecConfig |  |
| dns:zone:disableDnssecConfig | POST /v2/zones/{zone_id}/disable-dnssec | dns:zone:disableDnssecConfig |  |
| dns:zone:getDnssecConfig | GET /v2/zones/{zone_id}/dnssec | dns:zone:getDnssecConfig |  |
| dns:zone:createAuthorizeTxtRecord | POST /v2/authorize-txtrecord | dns:zone:createAuthorizeTxtRecord |  |
| dns:zone:getAuthorizeTxtRecord | GET /v2/authorize-txtrecord | dns:zone:getAuthorizeTxtRecord |  |
| dns:zone:createAuthorizeTxtRecord | POST /v2/authorize-txtrecord/{id}/verify | dns:zone:createAuthorizeTxtRecord |  |
| dns:ptr:update | PUT /v2.1/ptrs/{ptr_id} | dns:ptr:update |  |
| dns:ptr:delete | DELETE /v2.1/ptrs/{ptr_id} | dns:ptr:delete |  |
| dns:ptr:create | POST /v2.1/ptrs | dns:ptr:create |  |
| dns:ptr:list | GET /v2.1/ptrs | dns:ptr:list |  |
| dns:ptr:get | GET /v2.1/ptrs/{ptr_id} | dns:ptr:get |  |
| dns:zone:get | GET /v2.1/zones/{zone_id}/lines | dns:zone:get |  |
| dns:zone:setStatus | PUT /v2/zones/{zone_id}/statuses | dns:zone:setStatus |  |
