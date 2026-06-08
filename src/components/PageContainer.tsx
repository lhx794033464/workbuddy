'use client';

import { cn } from '@/lib/utils';
import { ReactNode } from 'react';

interface PageHeaderProps {
  /** 页面标题 */
  title: string;
  /** 副标题/描述 */
  description?: string;
  /** 右侧操作区(按钮组等) */
  actions?: ReactNode;
  /** 自定义类名 */
  className?: string;
}

/**
 * 统一页面标题组件
 *
 * 解决各页面 padding/header 结构不一致问题:
 * - customers: text-2xl + text-gray-900 + flex gap-4
 * - dashboard: text-xl + text-gray-800
 * - commissions: text-2xl font-bold + description
 * - todos: text-lg font-semibold
 *
 * 现统一为: 标题(24px/bold) + 描述(sm/muted) + 操作区(flex)
 */
export function PageHeader({
  title,
  description,
  actions,
  className,
}: PageHeaderProps) {
  return (
    <div
      className={cn(
        'flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4',
        className
      )}
    >
      <div>
        <h1 className="text-2xl font-bold text-foreground">{title}</h1>
        {description && (
          <p className="text-sm text-muted-foreground mt-1">{description}</p>
        )}
      </div>
      {actions && <div className="flex gap-2">{actions}</div>}
    </div>
  );
}

interface PageContainerProps {
  /** 页面内容 */
  children: ReactNode;
  /** 是否使用标准内边距(默认 true) */
  padded?: boolean;
  /** 自定义类名 */
  className?: string;
}

/**
 * 统一页面容器组件
 *
 * 解决 p-4/p-6 混用问题:
 * - customers: p-4 sm:p-6
 * - commissions: p-4 sm:p-6
 * - dashboard: p-6 (无 sm 响应式)
 * - todos: p-4 sm:p-6
 *
 * 统一为: page-container 类 (p-4 sm:p-6 lg:p-8 min-h-screen)
 * 定义在 globals.css 中
 */
export function PageContainer({
  children,
  padded = true,
  className,
}: PageContainerProps) {
  return (
    <div className={cn(padded ? 'page-container' : undefined, className)}>
      {children}
    </div>
  );
}
