## GaussDB

来源：/Users/sailv/IdeaProjects/actions/pdf/GaussDB.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| gaussdb:instance:extend | POST /v3/{project_id}/instances/{instance_id}/action | gaussdb:instance:extend | gaussdb:instance:deleteInstance<br>gaussdb:instance:reduceReadonlyNode<br>gaussdb:instance:reduceNode |
| gaussdb:instance:listAll | GET /v3.3/{project_id}/instances | gaussdb:instance:listAll | gaussdb:instance:listCoordinatorNodes<br>gaussdb:instance:listComponents<br>gaussdb:instance:listFeatures<br>gaussdb:instance:resetPassword<br>gaussdb:instance:renameInstance<br>gaussdb:instance:restartInstance<br>gaussdb:instance:switchShard<br>gaussdb:instance:resizeFlavor |
| gaussdb:instance:getBalanceStatus | GET /v3/{project_id}/instances/{instance_id}/balance | gaussdb:instance:getBalanceStatus |  |
| gaussdb:instance:listAll | GET /v3/{project_id}/deployment-form | gaussdb:instance:listAll |  |
| gaussdb:instance:listPublicIps | GET /v3/{project_id}/instances/{instance_id}/public-ips?offset={offset}&limit={limit} | gaussdb:instance:listPublicIps | gaussdb:instance:bindEIP |
| gaussdb:instance:downloadSslCert | GET /v3/{project_id}/instances/{instance_id}/ssl-cert/download-link | gaussdb:instance:downloadSslCert | gaussdb:quota:listAll |
| gaussdb:instance:listHbaInfoHistory | GET /v3/{project_id}/instances/{instance_id}/hba-info/history | gaussdb:instance:listHbaInfoHistory | gaussdb:instance:listAll<br>gaussdb:instance:listReadonlyNodes |
| gaussdb:instance:autoEnlargePolicy | PUT /v3/{project_id}/instances/{instance_id}/auto-enlarge-policy | gaussdb:instance:autoEnlargePolicy | gaussdb:instance:updatePort |
| gaussdb:instance:extend | POST /v3/{project_id}/instances/{instance_id}/action | gaussdb:instance:extend |  |
| gaussdb:instance:listAll | GET /v3/{project_id}/instances/{instance_id}/auto-enlarge-policy | gaussdb:instance:listAll |  |
| gaussdb:instance:getBalanceStatus | GET /v3/{project_id}/instances/{instance_id}/balance | gaussdb:instance:getBalanceStatus |  |
| gaussdb:instance:listAll | GET /v3/{project_id}/deployment-form | gaussdb:instance:listAll |  |
| gaussdb:instance:listAll | GET /v3/{project_id}/redistribution-parameters | gaussdb:instance:listAll | gaussdb:instance:reduceNode<br>gaussdb:instance:start<br>gaussdb:instance:startMySQLCompatibility<br>gaussdb:instance:stop<br>gaussdb:instance:switchKmsTde |
| gaussdb:instance:switchReplica | POST /v3/{project_id}/instances/{instance_id}/switch-replica | gaussdb:instance:switchReplica | gaussdb:instance:switchShard<br>gaussdb:param:update<br>gaussdb:instance:updateFeatures<br>gaussdb:instance:updateDescription<br>gaussdb:instance:upgradeDatabaseVersion |
| gaussdb:instance:updateMySQLCompatibility | PUT /v3/{project_id}/instances/{instance_id}/mysql-compatibility | gaussdb:instance:updateMySQLCompatibility | gaussdb:param:update<br>gaussdb:param:listAll<br>gaussdb:instance:get<br>gaussdb:param:createParam<br>gaussdb:param:deleteParam<br>gaussdb:param:get<br>gaussdb:param:copy<br>gaussdb:param:reset |
| gaussdb:param:compare | POST /v3/{project_id}/configurations/comparison | gaussdb:param:compare | gaussdb:instance:listAll |
| gaussdb:param:check | GET /v3/{project_id}/configurations/name-validation?name={name} | gaussdb:param:check | gaussdb:param:applyParam |
| gaussdb:param:listAll | GET /v3/{project_id}/configurations/{config_id}/applied-histories | gaussdb:param:listAll |  |
| gaussdb:param:listAll | GET /v3/{project_id}/configurations/{config_id}/histories | gaussdb:param:listAll |  |
| gaussdb:instance:listAll | GET /v3/{project_id}/expansion-parameters | gaussdb:instance:listAll | gaussdb:instance:updateBackupPolicy<br>gaussdb:instance:getBackupPolicy<br>gaussdb:backup:listAll<br>gaussdb:backup:createBackup<br>gaussdb:backup:deleteBackup<br>gaussdb:instance:listRecoverableTimes<br>gaussdb:instance:createInstance |
| gaussdb:instance:listAll | GET /v3.1/{project_id}/restorable-instances | gaussdb:instance:listAll |  |
| gaussdb:instance:get | GET /v3.1/{project_id}/instance-snapshot?instance_id={instance_id}&backup_id={backup_id}&restore_time={restore_time} | gaussdb:instance:get |  |
| gaussdb:instance:updateBackupPolicy | PUT /v3/{project_id}/backups/policy | gaussdb:instance:updateBackupPolicy | gaussdb:instance:restoreInstanceInPlace<br>gaussdb:backup:stopBackup |
| gaussdb:instance:listAll | GET /v3.2/{project_id}/datastore/versions | gaussdb:instance:listAll |  |
| gaussdb:instance:listAll | GET /v3/{project_id}/instances/{instance_id}/available-flavors | gaussdb:instance:listAll |  |
| gaussdb:instance:listAll | GET /v3/{project_id}/storage-type | gaussdb:instance:listAll | gaussdb:instance:createDatabase<br>gaussdb:instance:createDatabaseUser |
| gaussdb:instance:createDatabaseSchema | POST /v3/{project_id}/instances/{instance_id}/schema | gaussdb:instance:createDatabaseSchema | gaussdb:instance:createDatabaseRole<br>gaussdb:instance:createDatabaseUser<br>gaussdb:instance:dropDatabase |
| gaussdb:instance:dropDatabaseSchema | DELETE /v3/{project_id}/instances/{instance_id}/schema | gaussdb:instance:dropDatabaseSchema | gaussdb:instance:grantDatabasePrivilege |
| gaussdb:instance:resetPassword | PUT /v3/{project_id}/instances/{instance_id}/db-user/password | gaussdb:instance:resetPassword | gaussdb:instance:listDatabases |
| gaussdb:instance:listDatabaseUsers | GET /v3/{project_id}/instances/{instance_id}/db-users | gaussdb:instance:listDatabaseUsers |  |
| gaussdb:instance:listSchemas | GET /v3/{project_id}/instances/{instance_id}/schemas | gaussdb:instance:listSchemas |  |
| gaussdb:instance:listDatabaseRoles | GET /v3.1/{project_id}/instances/{instance_id}/db-role | gaussdb:instance:listDatabaseRoles | gaussdb:instance:listTables |
| gaussdb:instance:addHbaInfo | POST /v3/{project_id}/instances/{instance_id}/hba-info | gaussdb:instance:addHbaInfo |  |
| gaussdb:instance:dropHbaInfo | DELETE /v3/{project_id}/instances/{instance_id}/hba-info | gaussdb:instance:dropHbaInfo |  |
| gaussdb:instance:listHbaInfo | GET /v3/{project_id}/instances/{instance_id}/hba-info | gaussdb:instance:listHbaInfo |  |
| gaussdb:instance:updateHbaInfo | PUT /v3/{project_id}/instances/{instance_id}/hba-info | gaussdb:instance:updateHbaInfo |  |
| gaussdb:instance:restoreHbaInfo | PUT /v3/{project_id}/instances/{instance_id}/restore-hba-info | gaussdb:instance:restoreHbaInfo |  |
| gaussdb:instance:operateSlowLog | POST /v3/{project_id}/instances/{instance_id}/slow-log/download | gaussdb:instance:operateSlowLog |  |
| gaussdb:instance:listErrorLog | GET /v3/{project_id}/instances/{instance_id}/error-log | gaussdb:instance:listErrorLog |  |
| gaussdb:instance:getLogCollectionStatus | GET /v3/{project_id}/instances/{instance_id}/error-log/switch/status | gaussdb:instance:getLogCollectionStatus |  |
| gaussdb:instance:downloadSlowLog | GET /v3/{project_id}/instances/{instance_id}/slow-log/download | gaussdb:instance:downloadSlowLog |  |
| gaussdb:instance:operateRunningLog | POST /v3/{project_id}/instances/{instance_id}/error-log/switch/{status} | gaussdb:instance:operateRunningLog | gaussdb:disasterRecovery:create |
| gaussdb:disasterRecovery:keeplog | POST /v3.5/{project_id}/instances/{instance_id}/disaster-recovery/keep-log-stop | gaussdb:disasterRecovery:keeplog | gaussdb:disasterRecovery:simulation<br>gaussdb:disasterRecovery:failover<br>gaussdb:disasterRecovery:create<br>gaussdb:disasterRecovery:switchover<br>gaussdb:disasterRecovery:release<br>gaussdb:instance:listRecord |
| gaussdb:disasterRecovery:listAll | GET /v3.5/{project_id}/instances/{instance_id}/disaster-recovery/monitor | gaussdb:disasterRecovery:listAll | gaussdb:task:delete<br>gaussdb:task:listAll |
| gaussdb:task:get | GET /v3/{project_id}/jobs?id={id} | gaussdb:task:get |  |
| gaussdb:instance:listAll | GET /v3.1/{project_id}/recycle-instances | gaussdb:instance:listAll | gaussdb:instance:setRecyclePolicy<br>gaussdb:instance:getRecyclePolicy<br>gaussdb:metric:list |
| gaussdb:metric:list | GET /v3/{project_id}/instances/metric-name | gaussdb:metric:list | gaussdb:tag:listAll<br>gaussdb:tag:create<br>gaussdb:tag:delete |
| gaussdb:instance:getDiskUsage | GET /v3/{project_id}/instances/{instance_id}/volume-usage | gaussdb:instance:getDiskUsage |  |
| gaussdb:instance:getDiskUsage | GET /v3/{project_id}/instances/{instance_id}/shard-volume-usage | gaussdb:instance:getDiskUsage | gaussdb:quota:update |
| gaussdb:quota:listAll | GET /v3/{project_id}/enterprise-projects/quotas | gaussdb:quota:listAll |  |
| gaussdb:quota:listAll | POST /v3/{project_id}/enterprise-projects/remaining-quotas | gaussdb:quota:listAll |  |
| gaussdb:instance:upgradeDatabaseVersion | POST /v3.1/{project_id}/instances/db-upgrade/candidate-versions | gaussdb:instance:upgradeDatabaseVersion |  |
| gaussdb:instance:upgradeDatabaseVersion | GET /v3.1/{project_id}/instances/{instance_id}/db-upgrade/candidate-versions | gaussdb:instance:upgradeDatabaseVersion |  |
| gaussdb:instance:upgradeDatabaseVersion | PUT /v3/{project_id}/instances/db-upgrade | gaussdb:instance:upgradeDatabaseVersion | gaussdb:instance:getSlowSqlDetail<br>gaussdb:instance:listSlowSql |
| gaussdb:instance:listSlowSqlExecuteNode | POST /v3/{project_id}/instances/{instance_id}/slow-sql-execute-node | gaussdb:instance:listSlowSqlExecuteNode |  |
| gaussdb:instance:getSlowSqlDetail | POST /v3/{project_id}/instances/{instance_id}/global-slow-sql-detail | gaussdb:instance:getSlowSqlDetail |  |
| gaussdb:instance:listFullSqls | POST /v3/{project_id}/instances/{instance_id}/list-full-sqls | gaussdb:instance:listFullSqls |  |
| gaussdb:instance:listFullSqlStatistics | POST /v3/{project_id}/instances/{instance_id}/list-full-sql-statistics | gaussdb:instance:listFullSqlStatistics |  |
| gaussdb:instance:listFullSqlSwitches | GET /v3/{project_id}/instances/{instance_id}/full-sql-switches | gaussdb:instance:listFullSqlSwitches | gaussdb:instance:listSqlLinks<br>gaussdb:instance:getFullSql |
| gaussdb:instance:enableFullSql | POST /v3/{project_id}/instances/{instance_id}/full-sqls/start | gaussdb:instance:enableFullSql | gaussdb:instance:disableFullSql<br>gaussdb:instance:listTopSql |
| gaussdb:instance:listDatabases | POST /v3/{project_id}/instances/{instance_id}/parse/schema-table | gaussdb:instance:listDatabases | gaussdb:instance:createSQLLimitRule<br>gaussdb:instance:deleteSQLLimitRule |
| gaussdb:instance:getSQLLimitRuleTemplate | GET /v3/{project_id}/instances/{instance_id}/list-node-limit-sql-model | gaussdb:instance:getSQLLimitRuleTemplate |  |
| gaussdb:instance:getSQLLimitRules | POST /v3.1/{project_id}/instances/{instance_id}/limit-task-list | gaussdb:instance:getSQLLimitRules |  |
| gaussdb:instance:getSQLLimitRule | GET /v3.1/{project_id}/instances/{instance_id}/limit-task/{task_id} | gaussdb:instance:getSQLLimitRule |  |
| gaussdb:instance:synchronizeSQLLimitRule | POST /v3/{project_id}/instances/{instance_id}/sync-limit-task | gaussdb:instance:synchronizeSQLLimitRule | gaussdb:instance:updateSQLLimitRule |
| gaussdb:instance:listKeyViewExecuteNode | POST /v3/{project_id}/instances/{instance_id}/key-view-execute-node | gaussdb:instance:listKeyViewExecuteNode | gaussdb:instance:listRealTimeSession<br>gaussdb:instance:listTransaction<br>gaussdb:instance:listSessionWaitEvents |
| gaussdb:instance:getAutoKillTransactionConfig | GET /v3/{project_id}/instances/{instance_id}/transactions/get-auto-kill-config | gaussdb:instance:getAutoKillTransactionConfig |  |
| gaussdb:instance:getSlowSqlPlan | GET /v3/{project_id}/instances/{instance_id}/slow-sql/optimization/plan | gaussdb:instance:getSlowSqlPlan | gaussdb:instance:getSlowSqlStack<br>gaussdb:instance:killFreeSession<br>gaussdb:instance:killSession<br>gaussdb:instance:killTransaction |
| gaussdb:instance:generateWdr | POST /v3/{project_id}/instances/{instance_id}/wdr-snapshots/collect | gaussdb:instance:generateWdr | gaussdb:instance:createWdrSnapshot |
| gaussdb:instance:getWdrSnapshotStatus | GET /v3/{project_id}/instances/{instance_id}/wdr-snapshot/status | gaussdb:instance:getWdrSnapshotStatus |  |
| gaussdb:instance:switchWdrSnapshotStatus | PUT /v3/{project_id}/instances/{instance_id}/wdr-snapshot/status | gaussdb:instance:switchWdrSnapshotStatus | gaussdb:instance:bindLtsConfig |
| gaussdb:instance:listLtsConfigs | GET /v3/{project_id}/instances/logs/lts-config | gaussdb:instance:listLtsConfigs |  |
| gaussdb:instance:unbindLtsConfig | DELETE /v3/{project_id}/instances/logs/lts-config | gaussdb:instance:unbindLtsConfig | gaussdb:instance:operateAspReport<br>gaussdb:instance:listAspReport |
| gaussdb:instance:operateAspReport | PUT /v3/{project_id}/instances/{instance_id}/asp/status | gaussdb:instance:operateAspReport | gaussdb:alarm:list |
| gaussdb:alarm:list | GET /v3/{project_id}/instances/alarm-statistics | gaussdb:alarm:list | gaussdb:instance:listAll |
