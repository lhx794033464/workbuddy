'use client';

import { cn } from '@/lib/utils';
import { ReactNode } from 'react';

interface EmptyStateProps {
  /** 图标 */
  icon?: ReactNode;
  /** 标题 */
  title: string;
  /** 描述文字 */
  description?: string;
  /** 操作按钮 */
  action?: ReactNode;
  /** 自定义类名 */
  className?: string;
}

/**
 * 统一空状态组件
 *
 * 替代原先各页面不统一的空状态:
 * - "暂无客户数据，点击"添加客户"开始创建" (customers)
 * - "未获取到客户信息" (customers sync)
 * - "未获取到客户信息" (customers detail)
 * - 隐藏的空列表不提示 (commissions 等)
 *
 * 用法:
 * <EmptyState
 *   icon={<Users />}
 *   title="暂无数据"
 *   description="点击添加按钮创建第一条数据"
 *   action={<Button>添加</Button>}
 * />
 */
export function EmptyState({
  icon,
  title,
  description,
  action,
  className,
}: EmptyStateProps) {
  return (
    <div
      className={cn(
        'flex flex-col items-center justify-center py-12 text-center',
        className
      )}
    >
      {icon && (
        <div className="mb-4 text-muted-foreground/60">{icon}</div>
      )}
      <p className="text-base font-medium text-foreground mb-1">{title}</p>
      {description && (
        <p className="text-sm text-muted-foreground max-w-sm">{description}</p>
      )}
      {action && <div className="mt-5">{action}</div>}
    </div>
  );
}
